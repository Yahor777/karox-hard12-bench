You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Cannot disable middleware in settings when referencing middleware by its object

<!--

Thanks for taking an interest in Scrapy!

If you have a question that starts with "How to...", please see the Scrapy Community page: https://scrapy.org/community/.
The GitHub issue tracker's purpose is to deal with bug reports and feature requests for the project itself.

Keep in mind that by filing an issue, you are expected to comply with Scrapy's Code of Conduct, including treating everyone with respect: https://github.com/scrapy/scrapy/blob/master/CODE_OF_CONDUCT.md

The following is a suggested template to structure your issue, you can find more guidelines at https://doc.scrapy.org/en/latest/contributing.html#reporting-bugs

-->

### Description

In the `custom_settings` of a spider, it seems not to be possible to disable a middleware by setting its value to `None` when the middleware is referenced by its object. The docs suggest that referencing a callable object by its object should be equivalent to referencing by import path string: https://docs.scrapy.org/en/2.13/topics/settings.html#import-paths-and-classes

### Steps to Reproduce

1. Generate a new project with `scrapy startproject`.
2. Define a simple spider that tries to disable default downloader middleware HttpAuthMiddleware:
```python
import scrapy
from scrapy.downloadermiddlewares.httpauth import HttpAuthMiddleware


class QuotesSpider(scrapy.Spider):
    name = "quotes"
    start_urls = ['http://quotes.toscrape.com/page/1/']

    custom_settings = {
        "DOWNLOADER_MIDDLEWARES": {
            HttpAuthMiddleware: None,
        },
    }

    def parse(self, response):
        for quote in response.css('div.quote'):
            yield {
                'author': quote.css('small.author::text').get(),
                'tags': quote.css('div.tags a.tag::text').getall(),
            }
```
3. Run `scrapy crawl quotes`

**Expected behavior:** `scrapy.downloadermiddlewares.httpauth.HttpAuthMiddleware` gets disabled.

**Actual behavior:** `'scrapy.downloadermiddlewares.httpauth.HttpAuthMiddleware'` is logged by Scrapy as one of the `Enabled downloader middlewares` and is active.

<details>
<summary>Log excerpt for referencing middleware by object</summary>

```
2025-06-25 19:36:54 [scrapy.middleware] INFO: Enabled downloader middlewares:
['scrapy.downloadermiddlewares.offsite.OffsiteMiddleware',
 'scrapy.downloadermiddlewares.robotstxt.RobotsTxtMiddleware',
 'scrapy.downloadermiddlewares.httpauth.HttpAuthMiddleware',
 'scrapy.downloadermiddlewares.downloadtimeout.DownloadTimeoutMiddleware',
 'scrapy.downloadermiddlewares.defaultheaders.DefaultHeadersMiddleware',
 'scrapy.downloadermiddlewares.useragent.UserAgentMiddleware',
 'scrapy.downloadermiddlewares.retry.RetryMiddleware',
 'scrapy.downloadermiddlewares.redirect.MetaRefreshMiddleware',
 'scrapy.downloadermiddlewares.httpcompression.HttpCompressionMiddleware',
 'scrapy.downloadermiddlewares.redirect.RedirectMiddleware',
 'scrapy.downloadermiddlewares.cookies.CookiesMiddleware',
 'scrapy.downloadermiddlewares.httpproxy.HttpProxyMiddleware',
 'scrapy.downloadermiddlewares.stats.DownloaderStats']
```

</details>

**Reproduces how often:** Always


When I change the spider `custom_settings` to reference the middleware by import path string, the middleware is disabled as expected.

```diff
    custom_settings = {
        "DOWNLOADER_MIDDLEWARES": {
-            HttpAuthMiddleware: None,
+           "scrapy.downloadermiddlewares.httpauth.HttpAuthMiddleware": None,
        },
    }

```

<details>
<summary>Log excerpt for referencing middleware import path string</summary>

```
2025-06-25 19:43:27 [scrapy.middleware] INFO: Enabled downloader middlewares:
['scrapy.downloadermiddlewares.offsite.OffsiteMiddleware',
 'scrapy.downloadermiddlewares.robotstxt.RobotsTxtMiddleware',
 'scrapy.downloadermiddlewares.downloadtimeout.DownloadTimeoutMiddleware',
 'scrapy.downloadermiddlewares.defaultheaders.DefaultHeadersMiddleware',
 'scrapy.downloadermiddlewares.useragent.UserAgentMiddleware',
 'scrapy.downloadermiddlewares.retry.RetryMiddleware',
 'scrapy.downloadermiddlewares.redirect.MetaRefreshMiddleware',
 'scrapy.downloadermiddlewares.httpcompression.HttpCompressionMiddleware',
 'scrapy.downloadermiddlewares.redirect.RedirectMiddleware',
 'scrapy.downloadermiddlewares.cookies.CookiesMiddleware',
 'scrapy.downloadermiddlewares.httpproxy.HttpProxyMiddleware',
 'scrapy.downloadermiddlewares.stats.DownloaderStats']
```

</details>



### Versions

```
Scrapy       : 2.13.2
lxml         : 5.4.0
libxml2      : 2.13.8
cssselect    : 1.3.0
parsel       : 1.10.0
w3lib        : 2.3.1
Twisted      : 25.5.0
Python       : 3.12.9 (main, Feb  4 2025, 14:38:38) [Clang 16.0.0 (clang-1600.0.26.6)]
pyOpenSSL    : 25.1.0 (OpenSSL 3.5.0 8 Apr 2025)
cryptography : 45.0.4
Platform     : macOS-15.5-arm64-arm-64bit
```

