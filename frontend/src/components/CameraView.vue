<template>
  <div class="camera-wrapper">
    <video ref="videoEl" autoplay playsinline muted class="camera-feed" />
    <canvas ref="canvasEl" class="hidden-canvas" />
  </div>
</template>

<script setup>
import { ref, onMounted, onUnmounted } from 'vue'

const emit = defineEmits(['ready'])
const videoEl = ref(null)
const canvasEl = ref(null)
let stream = null

onMounted(async () => {
  stream = await navigator.mediaDevices.getUserMedia({ video: true })
  videoEl.value.srcObject = stream
  videoEl.value.onloadedmetadata = () => emit('ready', videoEl, canvasEl)
})

onUnmounted(() => {
  stream?.getTracks().forEach(t => t.stop())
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
.hidden-canvas {
  display: none;
}
</style>
