import sys
import time
import cv2
import mss
import numpy
import speech_recognition
from mss import mss


def escuchar_comando(r, source):
  try:
    audio = r.listen(source, timeout=2, phrase_time_limit=3)
    comando = r.recognize_google(audio, language='es-ES')
    print(f"Comando detectado: {comando}")
    return comando.lower()
  except Exception:
    return ""


def detectar_cambio(frame_actual, frame_anterior, umbral=500000):
  if frame_anterior is None:
    return True
  diff = cv2.absdiff(frame_actual, frame_anterior)
  gray = cv2.cvtColor(diff, cv2.COLOR_BGR2GRAY)
  _, thresh = cv2.threshold(gray, 30, 255, cv2.THRESH_BINARY)
  return numpy.sum(thresh) > umbral


def main():
  r = speech_recognition.Recognizer()

  while True:
    print("\nEsperando comando 'Wake up' para iniciar...")
    with speech_recognition.Microphone() as source:
      r.adjust_for_ambient_noise(source, duration=1)
      comando_inicio = escuchar_comando(r, source)

      if "wake up" in comando_inicio or "despierta" in comando_inicio:
        print("¡Comando recibido! Iniciando monitoreo...")
        break

  frame_anterior = None

  with mss() as sct:
    monitor = sct.monitors[1]

    while True:
      img = sct.grab(monitor)
      frame = numpy.array(img)
      frame = cv2.cvtColor(frame, cv2.COLOR_BGRA2BGR)

      if detectar_cambio(frame, frame_anterior):
        cv2.imwrite("ejercicio.png", frame)
        print(
            "Cambio detectado. Ejercicio guardado. Esperando próximo movimiento..."
        )
        frame_anterior = frame.copy()

      ventana = cv2.resize(frame, (800, 450))
      cv2.imshow("Monitoreo Activo", ventana)

      tecla = cv2.waitKey(500) & 0xFF
      if tecla == 27:
        print("Saliendo...")
        break

      with speech_recognition.Microphone() as source:
        comando_fin = escuchar_comando(r, source)
        if "salir" in comando_fin or "apagar" in comando_fin:
          print("Apagando sistema...")
          break

  cv2.destroyAllWindows()


if __name__ == "__main__":
  main()