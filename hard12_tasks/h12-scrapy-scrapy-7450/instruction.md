You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

TLS context re-use regression in 2.15 leads to HTTP 421s for different hostnames on the same server

### Description

Hi all! Requesting different hostnames from the same server (at least for the website below) results in HTTP 421s since Scrapy 2.15. Downgrading to 2.14 or switching to `HttpxDownloadHandler` resolves the issue. Looking through the recent changes my hunch is that this relates to the TLS context re-use introduced in https://github.com/scrapy/scrapy/pull/7353, but feel free to modify the issue title – it's been a while since I've worked on Scrapy internals ;)

### Steps to Reproduce

Install scrapy 2.15 and use `runspider` on this file.

```python
import scrapy


class SbnationSpider(scrapy.Spider):
    name = "sbnation"
    start_urls = [
        "https://www.peachtreehoops.com/archives/2026/4/1",
        "https://www.celticsblog.com/archives/2026/4/1",
    ]
    custom_settings = {
        'USER_AGENT': (
            "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
            "AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.10 "
            "Safari/605.1.1"
        ),
    }

    def parse(self, response):
        pass
```

**Expected behavior:** Both target URLs scraped with HTTP 200

**Actual behavior:** URL listed second returns with HTTP 200, URL listed first returns with HTTP 421

**Reproduces how often:** 100 %

### Versions

```
Scrapy       : 2.15.0
lxml         : 6.1.0
libxml2      : 2.14.6
cssselect    : 1.4.0
parsel       : 1.11.0
w3lib        : 2.4.1
Twisted      : 25.5.0
Python       : 3.14.4 (main, Apr  8 2026, 17:48:49) [GCC 15.2.1 20260209]
pyOpenSSL    : 26.0.0 (OpenSSL 3.5.6 7 Apr 2026)
cryptography : 46.0.7
Platform     : Linux-6.19.12-zen1-1-zen-x86_64-with-glibc2.43
```

### Additional context

```bash
jakob@Dobby % dig +short www.celticsblog.com
t.voxmedia.com.
vmtls-np.map.fastly.net.
199.232.193.246
199.232.197.246

jakob@Dobby % dig +short www.peachtreehoops.com
t.voxmedia.com.
vmtls-np.map.fastly.net.
199.232.193.246
199.232.197.246
```
