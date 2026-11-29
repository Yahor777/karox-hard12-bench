You are solving a software engineering issue in the supplied repository. Inspect the repository, implement the requested production-code change, and run appropriate tests. Do not stop at analysis when a code change is required. Do not search online, inspect repository remotes for the ready-made solution, or access issue/PR pages. Do not modify benchmark tests unless the task explicitly requires test changes. Do not commit, push, reset, or rewrite repository history. Leave the working tree containing your final solution.

Issue:

Bug in stochastic optimization that transformer types are not checked correctily in n.transformer_types

### Version Checks (indicate both or one)

- [x] I have confirmed this bug exists on the lastest [release](https://github.com/pypsa/pypsa/releases) of PyPSA.

- [x] I have confirmed this bug exists on the current [`master`](https://github.com/pypsa/pypsa/tree/master) branch of PyPSA.


### Issue Description

Using the stochastic optimization example from the docs/examples directory (https://github.com/PyPSA/PyPSA/blob/master/docs/examples/stochastic-optimization.ipynb) and adding a 2nd bus, and a transformer linking the two buses the following error occurs:

ValueError: The type(s) 100 MVA 220/110 kV do(es) not exist in n.transformer_types

indicating an error in power_flow.py and function apply_transformer_types().


The full error message looks like:
<details>
File C:\apps\miniconda3\envs\spyder\Lib\site-packages\pypsa\optimization\optimize.py:465, in OptimizationAccessor.__call__(self, snapshots, multi_investment_periods, transmission_losses, linearized_unit_commitment, model_kwargs, extra_functionality, assign_all_duals, solver_name, solver_options, compute_infeasibilities, **kwargs)
    462 n._multi_invest = int(multi_investment_periods)
    463 n._linearized_uc = linearized_unit_commitment
--> 465 n.consistency_check(strict=["unknown_buses"])
    466 m = n.optimize.create_model(
    467     sns,
    468     multi_investment_periods,
   (...)
    472     **model_kwargs,
    473 )
    474 if extra_functionality:

File C:\apps\miniconda3\envs\spyder\Lib\site-packages\pypsa\consistency.py:793, in NetworkConsistencyMixin.consistency_check(self, check_dtypes, strict)
    786     msg = (
    787         f"Invalid strict option(s) {set(strict) - set(strict_options)}. "
    788         f"Valid options are {strict_options}. Please check the documentation for "
    789         "more details on them."
    790     )
    791     raise ValueError(msg)
--> 793 self.calculate_dependent_values()
    795 # TODO: Check for bidirectional links with efficiency < 1.
    796 # TODO: Warn if any ramp limits are 0.
    797 
    798 # Per component checks
    799 for c in self.components:
    800     # Checks all components

File C:\apps\miniconda3\envs\spyder\Lib\site-packages\pypsa\network\power_flow.py:718, in calculate_dependent_values(self)
      0 <Error retrieving source code with stack_data see ipython/ipython#13598>

File C:\apps\miniconda3\envs\spyder\Lib\site-packages\pypsa\network\power_flow.py:477, in apply_transformer_types(n)
    471 missing_types = pd.Index(transformer_types_used).difference(n.c.transformer_types.names)
    472 """
    473 missing_types = pd.Index(
    474     n.c.transformers.static.loc[trafos_with_types_b, "type"].unique()
    475 ).difference(n.c.transformer_types.static.index)
    476 """
--> 477 if not missing_types.empty:
    478     msg = (
    479         f"The type(s) {', '.join(missing_types)} do(es) not exist in "
    480         f"n.transformer_types"
    481     )
    482     raise ValueError(msg)

ValueError: The type(s) 100 MVA 220/110 kV do(es) not exist in n.transformer_types
</details>

### Reproducible Example

```python
import pandas as pd
import pypsa

def test_stochastic_with_lines_and_tranformators():
    from pypsa.common import annuity
    
    # Scenario definitions - Gas price uncertainty
    SCENARIOS = ["low", "med", "high"]
    GAS_PRICES = {"low": 40, "med": 70, "high": 100}  # EUR/MWh_th
    PROB = {"low": 1/3, "med": 1/3, "high": 1/3}  # Scenario probabilities
    BASE = "low"  # Base scenario for network construction
    
    # System parameters
    FREQ = "3h"  # Time resolution
    LOAD_MW = 1  # Constant load (MW)
    SOLVER = "highs"  # Optimization solver
    
    # Time series data URL
    TS_URL = (
        "https://tubcloud.tu-berlin.de/s/pKttFadrbTKSJKF/download/time-series-lecture-2.csv"
    )
    
    # Load and process time series data
    ts = pd.read_csv(TS_URL, index_col=0, parse_dates=True)
    ts = ts.resample(FREQ).asfreq()  # Resample to 3-hour resolution
    
    # Technology data: investment costs, efficiencies, marginal costs
    TECH = {
        "solar": {"profile": "solar", "inv": 1e6, "m_cost": 0.01},
        "wind": {"profile": "onwind", "inv": 2e6, "m_cost": 0.02},
        "gas": {"inv": 7e5, "eff": 0.6},
        "lignite": {"inv": 1.3e6, "eff": 0.4, "m_cost": 130},
    }
    
    # Financial parameters
    FOM, DR, LIFE = 3.0, 0.03, 25  # Fixed O&M (%), discount rate, lifetime (years)
    
    # Calculate annualized capital costs
    for cfg in TECH.values():
        cfg["fixed_cost"] = (annuity(DR, LIFE) + FOM / 100) * cfg["inv"]

    def build_network(gas_price: float) -> pypsa.Network:
        n = pypsa.Network()
        n.set_snapshots(ts.index)
        n.snapshot_weightings = pd.Series(int(FREQ[:-1]), index=ts.index)  # 3-hour weights
    
        # Add bus and load
        n.add("Carrier", "AC")
        n.add("Bus", "DE1", carrier="AC")
        n.add("Bus", "DE2", carrier="AC")
        n.add("Load", "DE_load", bus="DE1", p_set=LOAD_MW)
        
        # Add Line, Link, and Transformers
        n.add(
            "Line", 
            "DE1-DE2", 
            bus0="DE1", 
            bus1="DE2", 
            carrier="AC", 
            type='679-AL1/86-ST1A 380.0', 
            length=1, 
            s_nom_extendable=True
        )
        n.add(
            "Link", 
            "DE1-DE2", 
            bus0="DE1", 
            bus1="DE2", 
            carrier="AC", 
            p_min_pu=-1, 
            p_nom_extendable=True
        )
        n.add(
            "Transformer", 
            "DE1-DE2", 
            bus0="DE1", 
            bus1="DE2", 
            type="100 MVA 220/110 kV"
        )
    
        # Add renewable generators (variable renewable energy)
        for tech in ["solar", "wind"]:
            cfg = TECH[tech]
            n.add(
                "Generator",
                tech,
                bus="DE1",
                p_nom_extendable=True,
                p_max_pu=ts[cfg["profile"]],  # Renewable availability profile
                capital_cost=cfg["fixed_cost"],
                marginal_cost=cfg["m_cost"],
            )
    
        # Add conventional generators (dispatchable)
        for tech in ["gas", "lignite"]:
            cfg = TECH[tech]
            # Gas marginal cost depends on gas price and efficiency
            mc = (gas_price / cfg.get("eff")) if tech == "gas" else cfg["m_cost"]
            n.add(
                "Generator",
                tech,
                bus="DE1",
                p_nom_extendable=True,
                efficiency=cfg.get("eff"),
                capital_cost=cfg["fixed_cost"],
                marginal_cost=mc,
            )
        return n

    n_stoch = build_network(GAS_PRICES[BASE])
    n_stoch.set_scenarios(PROB)
    
    for sc in SCENARIOS:
        n_stoch.generators.static.loc[(sc, "gas"), "marginal_cost"] = (
            GAS_PRICES[sc] / n_stoch.generators.static.loc[(sc, "gas"), "efficiency"]
        )
    
    status, ts = n_stoch.optimize(solver_name=SOLVER, log_to_console=False)

    assert (status == 'ok'), 'Error in stochastic optimization using a transformer.'    
    

test_stochastic_with_lines_and_tranformators()
```

### Expected Behavior

Do a proper stochastic optimization as in the example without transformers.

### Installed Versions

<details>
PyPSA 1.0.5
</details>

