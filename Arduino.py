import serial
import time
from suds.client import Client

#Funcion para consumir el servicio web que envia las coordenadas
def EnviarCoordenada(latitud, longitud):
	url = 'http://geoserver.jelasticlw.com.br/sisinfo/servlet/com.sistemasinformacion.apguardacoordenada?wsdl'
        client = Client(url, faults=False)
        client.set_options(port='pGuardaCoordenadaSoapPort')
        resp =  client.service.GRABACOORDENADA(Latitud=latitud, Longitud=longitud)
	print(resp)

#Abro el puerto Serial que aparece con la instruccion lsusb        
ser = serial.Serial("/dev/ttyACM0",baudrate=9600)

while 1:
	#Obtengo los valores del puerto serial
        read = ser.readline()
	#Divido los datos obtenidos Latitud|Longitud
	coord = read.split("|") 

	try:
		#Envio coordenadas a traves del webservices
		print(coord)
                EnviarCoordenada(coord[0], coord[1])
	except:
		pass

	#Espero 5 segundos antes de enviar otra coordenada
	time.sleep(5)

#Cierro el puerto serial
ser.close()
