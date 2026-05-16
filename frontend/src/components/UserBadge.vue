<template>
  <div v-if="user" class="badge" :class="authorized ? 'ok' : 'deny'">
    <span class="icon">{{ authorized ? '✓' : '✗' }}</span>
    <div class="info">
      <span class="name">{{ user }}</span>
      <span v-if="confidence" class="conf">{{ confidence }}% confianza</span>
    </div>
  </div>
  <div v-else-if="faceDetected === false && scanning" class="badge idle">
    <span class="icon">◌</span>
    <span class="name">Sin cara detectada</span>
  </div>
</template>

<script setup>
defineProps({
  user: String,
  authorized: Boolean,
  confidence: Number,
  faceDetected: Boolean,
  scanning: Boolean,
})
</script>

<style scoped>
.badge {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 10px 18px;
  border-radius: 10px;
  min-width: 200px;
}
.ok   { background: #14532d55; border: 1px solid #22c55e66; }
.deny { background: #7f1d1d55; border: 1px solid #ef444466; }
.idle { background: #1e293b;   border: 1px solid #334155;   }
.icon { font-size: 1.4rem; }
.info { display: flex; flex-direction: column; }
.name { font-size: 0.95rem; font-weight: 600; color: #e2e8f0; }
.conf { font-size: 0.75rem; color: #94a3b8; }
</style>
