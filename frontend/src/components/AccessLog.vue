<template>
  <div class="log-panel">
    <h2 class="log-title">Historial</h2>
    <div v-if="entries.length === 0" class="log-empty">Sin registros aún</div>
    <TransitionGroup name="slide" tag="ul" class="log-list">
      <li v-for="entry in entries" :key="entry.id" class="log-entry" :class="entry.authorized ? 'ok' : 'deny'">
        <img v-if="entry.thumbnail" :src="entry.thumbnail" class="log-thumb" />
        <div class="log-info">
          <span class="log-name">{{ entry.user ?? 'Desconocido' }}</span>
          <span class="log-confidence" v-if="entry.confidence">{{ entry.confidence }}% similitud</span>
          <span class="log-time">{{ entry.time }}</span>
        </div>
        <span class="log-badge">{{ entry.authorized ? '✓' : '✗' }}</span>
      </li>
    </TransitionGroup>
  </div>
</template>

<script setup>
defineProps({ entries: { type: Array, default: () => [] } })
</script>

<style scoped>
.log-panel {
  width: 220px;
  display: flex;
  flex-direction: column;
  gap: 10px;
}
.log-title {
  font-size: 0.7rem;
  letter-spacing: 3px;
  text-transform: uppercase;
  color: #475569;
  margin: 0;
}
.log-empty {
  font-size: 0.8rem;
  color: #334155;
  text-align: center;
  padding: 20px 0;
}
.log-list {
  list-style: none;
  padding: 0;
  margin: 0;
  display: flex;
  flex-direction: column;
  gap: 8px;
  max-height: 400px;
  overflow-y: auto;
}
.log-entry {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 8px;
  border-radius: 8px;
  border: 1px solid transparent;
}
.ok   { background: #0f2d1a; border-color: #22c55e33; }
.deny { background: #2d0f0f; border-color: #ef444433; }
.log-thumb {
  width: 40px;
  height: 40px;
  object-fit: cover;
  border-radius: 6px;
  flex-shrink: 0;
}
.log-info {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 2px;
  min-width: 0;
}
.log-name {
  font-size: 0.85rem;
  font-weight: 600;
  color: #e2e8f0;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
.log-confidence {
  font-size: 0.7rem;
  color: #64748b;
}
.log-time {
  font-size: 0.65rem;
  color: #334155;
}
.log-badge {
  font-size: 1rem;
  flex-shrink: 0;
}
.slide-enter-active { transition: all 0.3s ease; }
.slide-enter-from   { opacity: 0; transform: translateY(-10px); }
</style>
