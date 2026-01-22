from machine import Pin
from time import sleep
import network

from microdot import Microdot

led_rosu=Pin(19, Pin.OUT)
led_rosu.off()


led_albastru=Pin(18, Pin.OUT)
led_albastru.off()

pagina="""
    <!DOCTYPE html>
    <meta http-equiv="refresh" content="10">
    <html>
        <head>
            <title> Pagina WEB cu actiune butoane </title>
        </head>
        <body>
            <p>
                <h1 align="center"> Butoane de actiune LED-uri </h1>
               <table border="2" align="center">
                <tr bgcolor="yellow">
                    <td>
                        <h2 align="center"> {text} </h2>
                    </td>
                </tr>
               </table>
            </p>
            <p align="center">
             <a href="/led?v=1"><button>ROSU</button></a>
             <a href="/led?v=2"><button>ALBASTRU</button></a>
             <a href="/"><button>RESET</button></a>
            </p>
        </body>
    </html>
    """

def conectare_retea(nume, parola):
    ap_if=network.WLAN(network.AP_IF)
    ap_if.active(True)
    ap_if.config(essid=nume, password=parola, authmode=3, channel=4, hidden=0)
    return ap_if.ifconfig()[0]



ip=conectare_retea("Microdot_web","12345678")
print("Conectare la IP = ",ip)

app=Microdot()

@app.route('/led')
def index(request):
    if int(request.args['v'])==1:
        led_rosu.on()
        led_albastru.off()
        text="LED ROSU ACTIVAT!"
    if int(request.args['v'])==2:
        led_rosu.off()
        led_albastru.on()
        text="LED ALBASTRU ACTIVAT!"
    raspuns=pagina.format(valoare_buton=int(request.args['v']), text=text)
    return raspuns, {'Content-type':'text/html'}



@app.route('/')
def index(request):
    led_rosu.off()
    led_albastru.off()
    raspuns=pagina.format(text="LEDU-uri ON/OFF inactive!")
    return raspuns, {'Content-type':'text/html'}

try:
    app.run(port=80)
except KeyboardInterrupt as err:
    print("Bye !")


