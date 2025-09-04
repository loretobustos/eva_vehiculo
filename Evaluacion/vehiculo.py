class Vehiculo():
    def __init__(self, id, nombreCliente, marca, modelo, anio, tipoMantencion, mantencion):
        self.id=id
        self.nombreCliente=nombreCliente
        self.marca=marca
        self.modelo=modelo
        self.anio=anio
        self.tipoMantencion=tipoMantencion
        self.mantencion=mantencion
    
    def mostrarVehiculo(self):
        return  "\nDatos del vehiculo\n"+\
                "Id                          : "+str(self.id)+"\n"+\
                "Nombre del cliente          : "+self.nombreCliente+"\n"+\
                "Marca                       : "+self.marca+"\n"+\
                "Modelo                      : "+self.modelo+"\n"+\
                "Año                         : "+self.anio+"\n"+\
                "Tipo de Mantencion          : "+self.tipoMantencion+"\n"+\
                self.mantencion.mostrarMantencion()