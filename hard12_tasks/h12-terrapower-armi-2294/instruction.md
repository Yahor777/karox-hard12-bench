You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Ensure settings file can be found when writing one DB from another

Loading a database from a different folder results in any written database file based on that database unable to be loaded.

The below script takes a reactor (any reactor will work) and:

1) writes it to a database in the same folder (this works)
2) Moves to a different folder
3) Reads the database from the first folder. 
4) Writes to a new database file in the current folder
5) Tries to load the written database file. 

Something in steps 3 or 4 is causing the blueprints to not be written in Step 4. This is causing step 5 to error. 

You could ommit steps 1 and 2 if you already have a database file created to test with. 

```python
"""Show how blueprints path is broken"""
import os
from armi import apps, configure


class TestingApp(apps.App):
    """Bare bones app"""

    name = "Test App"


configure(TestingApp())

from armi.bookkeeping.db.database import Database
from armi.bookkeeping.db.databaseInterface import DatabaseInterface

from armi.tests import TEST_ROOT
from armi.testing import loadTestReactor


# Load something. This can be anything.
o, r = loadTestReactor(TEST_ROOT)

# Write this reactor to a database file.
dbi = DatabaseInterface(r, o.cs)
dbi.initDB(fName="testDB1.h5")
db = dbi.database
db.writeToDB(r)
db.close()

# Let's move to a different folder
os.makedirs("sub", exist_ok=True)
os.chdir("sub")

# Now load the db again
with Database("..\\testDB1.h5", "r") as db:
    cs2 = db.loadCS()
    r2 = db.load(0, 0, cs=cs2)

# Now write this db to this folder
# This write is going to not write the blueprints to the database because the case setting path variable is wrong.
dbi = DatabaseInterface(r2, cs2)
dbi.initDB(fName="testDB2.h5")
db = dbi.database
db.writeToDB(r2)
db.close()

# Now load this db. It will fail.
with Database("testDB2.h5", "r") as db:
    cs3 = db.loadCS()
    r3 = db.load(0, 0, cs=cs3)

```
