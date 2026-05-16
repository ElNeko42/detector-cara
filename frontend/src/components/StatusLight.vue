<template>
  <div class="light-panel">
    <div class="light" :class="status" />
    <span class="label">{{ label }}</span>
  </div>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({ authorized: { type: Boolean, default: null } })

const status = computed(() => {
  if (props.authorized === null) return 'idle'
  return props.authorized ? 'green' : 'red'
})

const label = computed(() => {
  if (props.authorized === null) return 'EN ESPERA'
  return props.authorized ? 'AUTORIZADO' : 'DENEGADO'
})
</script>

<style scoped>
.light-panel {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 10px;
}
.light {
  width: 60px;
  height: 60px;
  border-radius: 50%;
  transition: background 0.4s, box-shadow 0.4s;
}
.idle {
  background: #444;
  box-shadow: 0 0 10px #0006;
}
.green {
  background: #22c55e;
  box-shadow: 0 0 30px #22c55eaa;
}
.red {
  background: #ef4444;
  box-shadow: 0 0 30px #ef4444aa;
  animation: pulse-red 0.6s infinite alternate;
}
@keyframes pulse-red {
  from { box-shadow: 0 0 20px #ef4444aa; }
  to   { box-shadow: 0 0 50px #ef4444ff; }
}
.label {
  font-size: 0.75rem;
  font-weight: 700;
  letter-spacing: 2px;
  color: #aaa;
}
</style>
