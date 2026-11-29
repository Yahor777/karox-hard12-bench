You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

ScanProsite.scan() just returns 2 matches while the web return 1010

```python
from Bio.ExPASy import ScanProsite

pattern = "[KLR]-[EKA]-M-x(2)-Q-[YF]-G-[YF]-[LV]-x-[ML]-F-[SGV]-x(2)-[WYF]-P-L-[AV]-[PA]-x(3)-[LV]-[ILV]-[VN]-N-x(2)-[EV]-x-[QRN]-x-D-x(2)-K"
url = "https://prosite.expasy.org/"

result=ScanProsite.scan(sig=pattern, mirror=url, output='xml', db='uniprot')

sequences=ScanProsite.read(result)
print(sequences) 
```

im running this code but i just get 2 matches. can someone point out the problem? 

Also, is uniprot the broadest db option available?

thank you
