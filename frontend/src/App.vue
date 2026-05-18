<template>
  <div class="app">
    <h1 class="title">Control de Acceso</h1>

    <div class="main-layout">
      <div class="left-panel">
        <StatusLight :authorized="authorized" />
        <DoorSimulation :is-open="authorized === true" />
      </div>

      <CameraView @ready="onCameraReady" :face-data="result" />

      <div class="right-panel">
        <div class="scanner-indicator" :class="{ active: loading }">
          {{ loading ? 'Analizando...' : 'Escaneando' }}
        </div>
        <UserBadge
          :user="result?.user"
          :authorized="result?.authorized"
          :confidence="result?.confidence"
          :face-detected="result?.face_detected"
          :scanning="scanning"
        />
      </div>

      <AccessLog :entries="history" />
    </div>

    <AlertDeny :trigger="denyTrigger" :multiple="isMultiple" />
  </div>
</template>

<script setup>
import { ref, watch } from 'vue'
import CameraView from './components/CameraView.vue'
import StatusLight from './components/StatusLight.vue'
import DoorSimulation from './components/DoorSimulation.vue'
import UserBadge from './components/UserBadge.vue'
import AlertDeny from './components/AlertDeny.vue'
import AccessLog from './components/AccessLog.vue'
import { useRecognition } from './composables/useRecognition.js'
import { playWelcome } from './composables/useSounds.js'

const videoRef = ref(null)
const canvasRef = ref(null)
const scanning = ref(false)
const denyTrigger = ref(false)
const isMultiple = ref(false)
const authorized = ref(null)
const history = ref([])
let entryId = 0
let lastState = null

const { result, thumbnail, loading, start } = useRecognition(videoRef, canvasRef)

watch(result, (val) => {
  if (!val) return

  if (val.multiple_faces) {
    if (lastState !== 'multiple') {
      isMultiple.value = true
      authorized.value = false
      denyTrigger.value = false
      setTimeout(() => (denyTrigger.value = true), 10)
      lastState = 'multiple'
    }
    return
  }

  isMultiple.value = false

  if (val.face_detected) {
    const newState = val.authorized ? 'ok' : 'deny'
    if (newState !== lastState) {
      if (val.authorized) {
        authorized.value = true
        playWelcome()
      } else {
        authorized.value = false
        denyTrigger.value = false
        setTimeout(() => (denyTrigger.value = true), 10)
      }
      history.value.unshift({
        id: ++entryId,
        user: val.user,
        authorized: val.authorized,
        confidence: val.confidence,
        thumbnail: thumbnail.value,
        time: new Date().toLocaleTimeString('es-ES', { hour: '2-digit', minute: '2-digit', second: '2-digit' }),
      })
      if (history.value.length > 20) history.value.pop()
      lastState = newState
    }
  } else {
    authorized.value = null
    lastState = null
  }
})

function onCameraReady(vRef, cRef) {
  videoRef.value = vRef.value
  canvasRef.value = cRef.value
  scanning.value = true
  start()
}
</script>

<style>
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
body { background: #0f172a; color: #e2e8f0; font-family: 'Segoe UI', sans-serif; }
</style>

<style scoped>
.app {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 32px;
  padding: 32px;
}
.title {
  font-size: 1.6rem;
  font-weight: 700;
  letter-spacing: 4px;
  text-transform: uppercase;
  color: #94a3b8;
}
.main-layout {
  display: flex;
  align-items: center;
  gap: 32px;
}
.left-panel, .right-panel {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 24px;
  min-width: 140px;
}
.scanner-indicator {
  font-size: 0.75rem;
  letter-spacing: 2px;
  color: #475569;
  text-transform: uppercase;
}
.scanner-indicator.active { color: #38bdf8; }
</style>
