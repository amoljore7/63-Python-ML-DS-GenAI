# Question 8: What happens when a module is imported? It runs once; a second import does not run it again.

import m08_demo_module        # first import: the module file runs once

import m08_demo_module        # second import: not loaded again, nothing printed

m08_demo_module.Display()
