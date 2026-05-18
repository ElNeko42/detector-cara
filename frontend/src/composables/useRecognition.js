import { ref } from 'vue'

const API_URL = 'http://localhost:8000/recognize'
const INTERVAL_MS = 1500

export function useRecognition(videoRef, canvasRef) {
  const result = ref(null)
  const thumbnail = ref(null)
  const loading = ref(false)
  let intervalId = null

  async function captureAndSend() {
    if (!videoRef.value || loading.value) return

    const canvas = canvasRef.value
    const ctx = canvas.getContext('2d')
    canvas.width = videoRef.value.videoWidth
    canvas.height = videoRef.value.videoHeight
    ctx.drawImage(videoRef.value, 0, 0)

    thumbnail.value = canvas.toDataURL('image/jpeg', 0.6)

    canvas.toBlob(async (blob) => {
      if (!blob) return
      loading.value = true
      const form = new FormData()
      form.append('file', blob, 'frame.jpg')

      try {
        const res = await fetch(API_URL, { method: 'POST', body: form })
        result.value = await res.json()
      } catch {
        result.value = null
      } finally {
        loading.value = false
      }
    }, 'image/jpeg', 0.8)
  }

  function start() {
    intervalId = setInterval(captureAndSend, INTERVAL_MS)
  }

  function stop() {
    clearInterval(intervalId)
  }

  return { result, thumbnail, loading, start, stop }
}
