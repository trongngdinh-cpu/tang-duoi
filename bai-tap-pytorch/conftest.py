"""LOI_GIAI=1 pytest: chấm thư mục loi_giai thay vì bài của bạn."""
import os
import sys
from pathlib import Path

import pytest
import torch

goc = Path(__file__).parent
sys.path.insert(0, str(goc / "loi_giai" if os.environ.get("LOI_GIAI") else goc))
torch.set_num_threads(2)


@pytest.fixture(autouse=True)
def hat_giong():
    torch.manual_seed(0)
