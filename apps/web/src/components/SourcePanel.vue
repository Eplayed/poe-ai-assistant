<script setup lang="ts">
import type { ReleaseSummary, SearchResult } from '../api'

defineProps<{
  summary: ReleaseSummary | null
  searchResult: SearchResult | null
}>()
</script>

<template>
  <aside class="panel source-panel">
    <div class="panel-header">
      <h2>来源</h2>
    </div>

    <div v-if="summary" class="source-list">
      <p><strong>数据目录</strong><br />{{ summary.releaseDir }}</p>
      <p><strong>天梯更新</strong><br />{{ summary.ladder.updatedAt || '-' }}</p>
      <p><strong>经济更新</strong><br />{{ summary.economy.updatedAt || '-' }}</p>
      <p><strong>国服样本</strong><br />{{ summary.cnMarket.source || '-' }}</p>
    </div>

    <div v-if="searchResult?.items.length" class="source-list">
      <p><strong>当前工具来源</strong><br />{{ searchResult.items[0].source }}</p>
      <p><strong>说明</strong><br />工具查询结果来自真实玩家详情聚合，不是模型猜测。</p>
    </div>

    <p v-if="!summary" class="muted">暂无来源信息。</p>
  </aside>
</template>
