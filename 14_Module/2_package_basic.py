'''
# Python Packages & Modules Guide
----------------------------------------------------------

## Core Definitions

### Module (모듈)
- A single `.py` file containing Python code
- Example: `math.py`, `utils.py`

### Package (패키지)
- A directory that contains multiple modules
- Python 3.3+: `__init__.py` is Optional (namespace packages)
- Python < 3.3: Requires `__init__.py` (regular packages)
- Still recommended to include for explicit control and compatibility
- Allows organizing related modules together

### Directory Structure (Python 3.3+)
my_package/              ← Package directory(parental package)
├── __init__.py         ← Optional (recommended for regular packages)
├── module1.py          ← Module
├── module2.py          ← Module
└── subpackage/         ← Sub-package(childrenal package)
    └── __init__.py     ← Optional (recommended)

----------------------------------------------------------

## How to Import (패키지 사용 방법)

Method 1: Import Package and Module
import package_name.module_name
- Usage: package_name.module_name.function()

Method 2: Import Specific Element from Module
from package_name.module_name import element_name
- Usage: element_name()

Method 3: Import All Elements from Module
from package_name.module_name import *
- Usage: function_name() (direct access)

----------------------------------------------------------

## Key Points

✓ **Package** = Directory with modules
✓ **Module** = Single `.py` file
✓ **`__init__.py`** = Optional in Python 3.3+ (not required, but recommended)
✓ Import syntax uses dot notation for hierarchy
✓ Python 3.3+ supports namespace packages (no `__init__.py` needed)  


ex.
    tensorflow.keras.layer.input
    matplotlib.pyplot
'''

import mypack.pack1.module1
mypack.pack1.module1.func1()

import mypack.pack1.module1 as m1
m1.func1()

from mypack.pack2.module1 import *
func3()

from mypack.pack2 import module1
module1.func4()

import mypack.pack3
mypack.pack1.module1

# from mypack.pack3 import module1
# module1.func5()


import sys
print(sys.path)
print(sys.builtin_module_names)
print(sys.modules)

'''
m1_project/                          
├── main.py                        
└── m1_utils/                         
    ├── __init__.py                
    ├── data_loader.py           
    ├── preprocessing.py           
    ├── metrics.py                
    └── model_utils.py 
'''
