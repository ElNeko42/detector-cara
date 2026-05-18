<template>
  <Transition name="fade">
    <div v-if="show" class="alert-bar">
      {{ message }}
    </div>
  </Transition>
</template>

<script setup>
import { watch, ref } from 'vue'

const props = defineProps({ trigger: Boolean, multiple: Boolean })
const show = ref(false)
const message = ref('')
let timer = null

watch(() => props.trigger, (val) => {
  if (!val) return
  message.value = props.multiple
    ? '⚠ SOLO UNA PERSONA A LA VEZ'
    : '⚠ ACCESO DENEGADO — Persona no autorizada'
  show.value = true
  playBeep()
  clearTimeout(timer)
  timer = setTimeout(() => (show.value = false), 2500)
})

function playBeep() {
  const ctx = new AudioContext()
  const osc = ctx.createOscillator()
  const gain = ctx.createGain()
  osc.connect(gain)
  gain.connect(ctx.destination)
  osc.type = 'square'
  osc.frequency.setValueAtTime(880, ctx.currentTime)
  gain.gain.setValueAtTime(0.3, ctx.currentTime)
  gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + 0.6)
  osc.start()
  osc.stop(ctx.currentTime + 0.6)
}
</script>

<style scoped>
.alert-bar {
  background: #ef4444;
  color: #fff;
  font-weight: 700;
  font-size: 0.9rem;
  letter-spacing: 1px;
  padding: 12px 24px;
  border-radius: 8px;
  text-align: center;
  box-shadow: 0 0 30px #ef444488;
}
.fade-enter-active, .fade-leave-active { transition: opacity 0.3s; }
.fade-enter-from, .fade-leave-to      { opacity: 0; }
</style>
