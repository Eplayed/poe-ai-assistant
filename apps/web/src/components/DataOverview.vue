<script setup lang="ts">
import type { ReleaseSummary } from '../api'

defineProps<{
  summary: ReleaseSummary | null
  loading: boolean
}>()
</script>

<template>
  <section class="panel">
    <div class="panel-header">
      <h2>数据概览</h2>
      <span v-if="loading" class="muted">读取中</span>
    </div>

    <div v-if="summary" class="metric-grid">
      <div>
        <span>样本玩家</span>
        <strong>{{ summary.ladder.sampledPlayers ?? '-' }}</strong>
      </div>
      <div>
        <span>技能索引</span>
        <strong>{{ summary.buildIndex.skillCount }}</strong>
      </div>
      <div>
        <span>装备索引</span>
        <strong>{{ summary.buildIndex.equipmentCount }}</strong>
      </div>
      <div>
        <span>经济物品</span>
        <strong>{{ summary.economy.itemCount ?? '-' }}</strong>
      </div>
    </div>

    <p v-else class="muted">等待后端数据。</p>
  </section>
</template>
