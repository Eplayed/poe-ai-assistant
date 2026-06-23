<script setup lang="ts">
import { ref } from 'vue'

const emit = defineEmits<{
  search: [{ type: 'skill' | 'equipment'; query: string }]
}>()

const type = ref<'skill' | 'equipment'>('skill')
const query = ref('能量')

function submit() {
  const q = query.value.trim()
  if (!q) return
  emit('search', { type: type.value, query: q })
}
</script>

<template>
  <section class="panel">
    <div class="panel-header">
      <h2>工具查询</h2>
    </div>

    <div class="segmented">
      <button :class="{ active: type === 'skill' }" @click="type = 'skill'">技能</button>
      <button :class="{ active: type === 'equipment' }" @click="type = 'equipment'">装备</button>
    </div>

    <form class="search-form" @submit.prevent="submit">
      <input v-model="query" placeholder="输入技能或装备名称" />
      <button type="submit">查询</button>
    </form>
  </section>
</template>
