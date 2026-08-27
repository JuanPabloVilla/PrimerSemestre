def total_factura(monto, vat=21):
    return monto + (monto*vat/100)

total = total_factura(1200,12)
print(total)
print(total_factura(10000,10))
print(total_factura(1000))