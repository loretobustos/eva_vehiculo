from mantencion import Mantencion
from vehiculo import Vehiculo

tipoMan=Vehiculo(1, "Juanito", "Renault", "Reno clio", 2006, "Amortiguadores",Mantencion("amortiguadores", 2005))
print(tipoMan.mostrarVehiculo())