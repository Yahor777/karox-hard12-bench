You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Consider Updated Lattice terminology to terms used by the MCNP Manual

Users (especially myself) have always been confused by the two `LAT`tice types in MCNP: "hexa-hedra", and "Hexagonal". I just noticed that in the [MCNP 6.3.1 manual](https://mcnp.lanl.gov/pdf_files/TechReport_2024_LANL_LA-UR-24-24602Rev.1_KuleszaAdamsEtAl.pdf#page=300) this terminology has been update for the better (for user confusion, not mathematical rigor):

> Lattice type.
> * n = 1 the cell describes a rectangular (square) lattice comprised of hexahedra with six faces.
> * n = 2 the cell describes a hexagonal (triangular) lattice

However currently `montepy.LatticeType` uses the old terminology. We have a few options:

1.Rename all `montepy.LatticeType` instances to comply, and making a breaking change. Not ideal.
2. Add these options as equivalent Enum instances that are not default, i.e., when read from a file it would still say `LatticeType.HEXAHEDRA` and not `LatticeType.RECTANGULAR`.
3. Add these as equivalent Enums, but as the default.

I think option 1 is a non-starter, and I am leaning towards option 3. 

Ideally to have no breaking changes `assert montepy.LatticeType.HEXAHEDRA == montepy.LatticeType.RECTANGULAR`. I will need to investigate if this is possible though.

