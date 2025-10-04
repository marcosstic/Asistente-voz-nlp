import pyaudio

def list_audio_devices():
    p = pyaudio.PyAudio()
    info = p.get_host_api_info_by_index(0)
    num_devices = info.get('deviceCount')
    
    print("\nDispositivos de audio disponibles:")
    print("================================")
    
    for i in range(0, num_devices):
        device = p.get_device_info_by_host_api_device_index(0, i)
        print(f"Dispositivo {i}: {device['name']}")
        print(f"   Canales de entrada: {device['maxInputChannels']}")
        print(f"   Frecuencia: {device['defaultSampleRate']} Hz")
        print("-" * 40)
    
    p.terminate()

if __name__ == "__main__":
    list_audio_devices()
