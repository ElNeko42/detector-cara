<template>
  <div class="camera-wrapper">
    <video ref="videoEl" autoplay playsinline muted class="camera-feed" />
    <canvas ref="overlayEl" class="overlay-canvas" />
    <canvas ref="canvasEl" class="hidden-canvas" />
  </div>
</template>

<script setup>
import { ref, watch, onMounted, onUnmounted } from 'vue'

const props = defineProps({
  faceData: { type: Object, default: null },
})

const emit = defineEmits(['ready'])
const videoEl = ref(null)
const overlayEl = ref(null)
const canvasEl = ref(null)
let stream = null

onMounted(async () => {
  stream = await navigator.mediaDevices.getUserMedia({ video: true })
  videoEl.value.srcObject = stream
  videoEl.value.onloadedmetadata = () => {
    overlayEl.value.width = videoEl.value.videoWidth
    overlayEl.value.height = videoEl.value.videoHeight
    emit('ready', videoEl, canvasEl)
  }
})

onUnmounted(() => stream?.getTracks().forEach(t => t.stop()))

watch(() => props.faceData, (data) => {
  const canvas = overlayEl.value
  if (!canvas) return
  const ctx = canvas.getContext('2d')
  ctx.clearRect(0, 0, canvas.width, canvas.height)

  if (!data?.face_box) return

  const { x, y, w, h } = data.face_box
  const authorized = data.authorized
  const multiple = data.multiple_faces

  const color = multiple ? '#f59e0b' : authorized ? '#22c55e' : '#ef4444'
  const label = multiple
    ? 'Solo 1 persona'
    : authorized
    ? `${data.user}  ${data.confidence}%`
    : data.confidence
    ? `Desconocido  ${data.confidence}%`
    : 'No autorizado'

  ctx.strokeStyle = color
  ctx.lineWidth = 3
  ctx.strokeRect(x, y, w, h)

  ctx.fillStyle = color
  const padding = 6
  const fontSize = Math.max(14, Math.round(canvas.width * 0.025))
  ctx.font = `bold ${fontSize}px 'Segoe UI', sans-serif`
  const textW = ctx.measureText(label).width
  ctx.fillRect(x, y - fontSize - padding * 2, textW + padding * 2, fontSize + padding * 2)

  ctx.fillStyle = '#000'
  ctx.fillText(label, x + padding, y - padding)

  const cornerLen = 20
  ctx.strokeStyle = color
  ctx.lineWidth = 4
  ;[
    [x, y, 1, 1], [x + w, y, -1, 1],
    [x, y + h, 1, -1], [x + w, y + h, -1, -1],
  ].forEach(([cx, cy, dx, dy]) => {
    ctx.beginPath()
    ctx.moveTo(cx + dx * cornerLen, cy)
    ctx.lineTo(cx, cy)
    ctx.lineTo(cx, cy + dy * cornerLen)
    ctx.stroke()
  })
})
</script>

<style scoped>
.camera-wrapper {
  position: relative;
  border-radius: 12px;
  overflow: hidden;
  box-shadow: 0 4px 24px #0006;
}
.camera-feed {
  width: 480px;
  height: 360px;
  object-fit: cover;
  display: block;
}
.overlay-canvas {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  pointer-events: none;
}
.hidden-canvas {
  display: none;
}
</style>
