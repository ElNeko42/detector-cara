<template>
  <div class="door-frame">
    <div class="door-panel" :class="{ open: isOpen }">
      <div class="door-knob" />
    </div>
    <div class="door-gap" />
    <p class="door-status">{{ isOpen ? '— ABIERTA —' : '— CERRADA —' }}</p>
  </div>
</template>

<script setup>
defineProps({ isOpen: { type: Boolean, default: false } })
</script>

<style scoped>
.door-frame {
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  width: 120px;
  position: relative;
}
.door-panel {
  width: 110px;
  height: 180px;
  background: linear-gradient(135deg, #8b5e3c, #6b4226);
  border: 4px solid #4a2c10;
  border-radius: 4px 4px 0 0;
  transform-origin: left center;
  transform: perspective(600px) rotateY(0deg);
  transition: transform 0.8s cubic-bezier(0.4, 0, 0.2, 1);
  position: relative;
  box-shadow: inset -6px 0 12px #0004;
}
.door-panel.open {
  transform: perspective(600px) rotateY(-75deg);
}
.door-knob {
  position: absolute;
  right: 12px;
  top: 50%;
  transform: translateY(-50%);
  width: 12px;
  height: 12px;
  border-radius: 50%;
  background: radial-gradient(circle at 35% 35%, #ffd700, #b8860b);
  box-shadow: 0 2px 4px #0006;
}
.door-gap {
  width: 110px;
  height: 8px;
  background: #2a1a08;
  border-left: 4px solid #4a2c10;
  border-right: 4px solid #4a2c10;
}
.door-status {
  width: 110px;
  text-align: center;
  font-size: 0.65rem;
  letter-spacing: 1px;
  color: #888;
  margin: 6px 0 0 0;
}
</style>
