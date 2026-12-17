"""N1 (PREREGISTRO-NORMALIZACION.md): B sin la normalización por rango de cada rasgo. Todo lo demás, igual."""
import os
import sys
from pathlib import Path

import numpy as np

os.environ["EXTRA"] = "0"
sys.path.insert(0, str(Path(__file__).resolve().parent))
import claude_code_r2 as b

b._rango01 = lambda canal: canal.astype(np.float32)  # el único cambio
Metodo = b.Metodo
