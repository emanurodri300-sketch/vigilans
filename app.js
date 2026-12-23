async function iniciarCamara() {
    try {
        const stream = await navigator.mediaDevices.getUserMedia({
            video: { facingMode: { ideal: "environment" } }
        });
        document.getElementById('camara').srcObject = stream;
    } catch (err) {
        console.error("Error al acceder a la cámara: ", err);
    }
}

async function capturar() {
    const video = document.getElementById('camara');
    const canvas = document.createElement('canvas');
    canvas.width = video.videoWidth;
    canvas.height = video.videoHeight;
    canvas.getContext('2d').drawImage(video, 0, 0);

    canvas.toBlob(async (blob) => {
        const formData = new FormData();
        formData.append('file', blob, 'captura.jpg');

        try {
            const response = await fetch('http://192.168.100.182:8000/resolver', {
                method: 'POST',
                body: formData
            });

            const data = await response.json();
            document.getElementById('resultado').innerText = data.respuesta;
        } catch (error) {
            console.error('Error enviando al servidor:', error);
        }
    }, 'image/jpeg', 0.8);
}

// Iniciar automáticamente
iniciarCamara();