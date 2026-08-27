def area_ciruclo (radio):
    pi = 3.1415
    return pi*radio**2

def volumne_cilindro(radio, alt):
    return area_ciruclo(radio)*alt
print(area_ciruclo(3))
print(volumne_cilindro(3,5))