import serial
import serial.tools.list_ports
import os
import time

# Tenta achar a porta
ports = list(serial.tools.list_ports.comports())
arduino_port = next((p.device for p in ports if "usbmodem" in p.device or "usbserial" in p.device), None)

if not arduino_port:
    print("❌ Verifique a conexão da antena!")
    exit()

arduino = serial.Serial(arduino_port, 115200, timeout=0.01)
print("📟 MONITOR DE ANOMALIAS INICIADO...")

try:
    while True:
        line = arduino.readline().decode('utf-8').strip()
        if line and line.isdigit():
            nivel = int(line)
            
            # Se o nível for alto, o Mac faz um som de "beep" de sistema
            # No Mac, o comando 'afplay' toca sons do sistema
            if nivel >= 1:
                # Toca um som curto de 'click' do macOS
                os.system('afplay /System/Library/Sounds/Tink.aiff &')
                print(f"⚠️ CAPTADO: Nível {nivel}")
                
            # Se chegar no nível máximo (Vermelho), toca um alerta
            if nivel == 5:
                os.system('afplay /System/Library/Sounds/Sosumi.aiff &')
                
except KeyboardInterrupt:
    arduino.close()
