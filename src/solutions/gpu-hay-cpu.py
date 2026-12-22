def nguong(cpu, gpu, chep, khoi_dong):
    loi = cpu - gpu - chep
    return khoi_dong // loi + 1 if loi > 0 else None
