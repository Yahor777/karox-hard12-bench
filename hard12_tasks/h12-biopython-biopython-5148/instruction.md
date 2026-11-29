You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

[CVE-2025-68463] `Bio.Entrez.DataHandler`, `Bio.Entrez.read`, `Bio.Entrez.parse` are vulnerable to XXE and SSRF

Hi!

The code in class `Bio.Entrez.DataHandler` — that is also powering API functions `Bio.Entrez.read` and `Bio.Entrez.parse` — parses arbitrary XML content in a way where contained DTD and XSD URLs are requested via a HTTP `GET` request through stdlib function `urllib.request.urlopen` unless a file with the same basename — the last path component of the URL — matches a local file in the filesystem based DTD cache (or XSD cache respectively):

https://github.com/biopython/biopython/blob/d07dde90e0eacbc562d5ed011165890e69a7bb71/Bio/Entrez/Parser.py#L581-L584

https://github.com/biopython/biopython/blob/d07dde90e0eacbc562d5ed011165890e69a7bb71/Bio/Entrez/Parser.py#L1126-L1131

That `urlopen` allows an attacker to craft XML that when parsed makes the parser do arbitrary(!) HTTP `GET` requests which can be used to e.g. access internal network resources or cause denial of service: the code is vulnerable to [server-side request forgery](https://en.wikipedia.org/wiki/Server-side_request_forgery) via a form of "doctype XXE" ([**X**ML e**x**ternal **e**ntity attack](https://en.wikipedia.org/wiki/XML_external_entity_attack)).

**Demo**: [`biopython_doctype_xxe_demo.py`](https://github.com/user-attachments/files/24154447/biopython_doctype_xxe_demo.py)

The very same code in Biopython is also vulnerable to MITM (due to not enforcing TLS) and cache poisoning (..), but that is secondary and likely goes away for free once the SSRF issue is plugged properly.

Official Python >=3.15 docs are now warning of problems like these at https://docs.python.org/3.15/library/pyexpat.html#xml.parsers.expat.xmlparser.ExternalEntityRefHandler .

I hope that you will find some complete fix to this problem, so that users are safe from attacks through BioPython's XML parser.

Thanks and best, Sebastian

CC @mdehoon @peterjc 




