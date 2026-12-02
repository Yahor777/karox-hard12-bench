You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Metal pointer-member promotion drops pointer advances in methods

A Metal struct whose pointer member is initialized directly from a constructor parameter, and whose method advances that member, loses the advance on every target, including the Metal round trip. The translation succeeds without a diagnostic.

```metal
#include <metal_stdlib>
using namespace metal;

struct Reader {
  const device uint* src;
  Reader(const device uint* s) : src(s) {}
  uint at(int i) const { return src[i]; }
  void next() { src += 2; }
};

kernel void read_words(
    const device uint* w [[buffer(0)]],
    device uint* out [[buffer(1)]],
    uint gid [[thread_position_in_grid]]) {
  Reader r(w);
  r.next();
  out[gid] = r.at(int(gid));
}
```

Expected: `out[gid] == w[gid + 2]`. Translated (Metal → Metal, also HLSL and GLSL):

```metal
static inline void Reader__next(thread Reader& self, const device uint* crosstl_ptr_src) {
    crosstl_ptr_src += 2;   // updates a by-value parameter only
}
...
Reader__next(r, w);
out_[gid] = Reader__at(r, w, int(gid));   // reads w[gid]
```

Cause: `MetalPreprocessor._pointer_promotion_plan` takes the historical direct-pointer promotion whenever every pointer member is initialized straight from a parameter. That path replaces `self.src` with a by-value promoted parameter but, unlike the derived-pointer path (`_promoted_pointer_offset_usage_is_supported` and the offset field), never checks whether a method mutates the member (`+=`, `-=`, `++`, `--`, assignment or `&src`).

Suggested fix: refuse direct promotion (return None, leaving the ordinary resource-aggregate lowering, which tracks offsets) when any non-static method mutates or takes the address of a promoted pointer member; or route such structs to the offset-carrying plan. A regression test should run the kernel above natively and compare with the original.

