<script setup lang="ts">
import type { SearchResult } from '../api'

defineProps<{
  searchResult: SearchResult | null
}>()
</script>

<template>
  <section class="panel main-panel">
    <div class="panel-header">
      <h2>问答工作台</h2>
      <span class="muted">M1 数据层</span>
    </div>

    <div class="placeholder">
      <h3>下一阶段接入 Agent</h3>
      <p>这里后续会展示流式回答、工具调用轨迹、RAG 引用和成本统计。</p>
    </div>

    <div v-if="searchResult" class="result-list">
      <h3>工具查询结果：{{ searchResult.query }}</h3>
      <article v-for="item in searchResult.items" :key="item.id" class="result-item">
        <div>
          <strong>{{ item.name }}</strong>
          <span v-if="item.originalName" class="muted"> / {{ item.originalName }}</span>
        </div>
        <p>使用人数：{{ item.count ?? '-' }}，占比：{{ item.percent ?? '-' }}%</p>
        <p v-if="item.classes?.length" class="muted">
          常见职业：
          {{ item.classes.slice(0, 3).map((c) => c.displayName || c.name).join(' / ') }}
        </p>
      </article>
      <p v-if="!searchResult.items.length" class="muted">没有找到匹配结果。</p>
    </div>
  </section>
</template>
