class Mantencion():
    def __init__(self, descripcion, fecha):
        self.descripcion=descripcion
        self.fecha=fecha

    def mostrarMantencion(self):
        motivoMantencion=self.descripcion+self.fecha
        return  "Detalle de la mantencion\n"+\
                "Descripcion          :"+str(self.descripcion)+"\n"+\
                "Fecha                :"+str(self.fecha)+"\n"+\
                "Estado de mantencion :"+str(motivoMantencion)