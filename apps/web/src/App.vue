<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { getSummary, searchEquipment, searchSkills, type ReleaseSummary, type SearchResult } from './api'
import AssistantPanel from './components/AssistantPanel.vue'
import DataOverview from './components/DataOverview.vue'
import SourcePanel from './components/SourcePanel.vue'
import ToolSearchPanel from './components/ToolSearchPanel.vue'

const summary = ref<ReleaseSummary | null>(null)
const searchResult = ref<SearchResult | null>(null)
const loading = ref(false)
const error = ref('')

async function loadSummary() {
  loading.value = true
  error.value = ''
  try {
    summary.value = await getSummary()
  } catch (err) {
    error.value = err instanceof Error ? err.message : '加载失败'
  } finally {
    loading.value = false
  }
}

async function handleSearch(payload: { type: 'skill' | 'equipment'; query: string }) {
  loading.value = true
  error.value = ''
  try {
    searchResult.value = payload.type === 'skill'
      ? await searchSkills(payload.query)
      : await searchEquipment(payload.query)
  } catch (err) {
    error.value = err instanceof Error ? err.message : '搜索失败'
  } finally {
    loading.value = false
  }
}

onMounted(loadSummary)
</script>

<template>
  <main class="app-shell">
    <header class="topbar">
      <div>
        <p class="eyebrow">PoE2 AI Assistant · 0.1</p>
        <h1>流放AI助手</h1>
      </div>
      <button class="icon-button" :disabled="loading" title="刷新数据摘要" @click="loadSummary">刷新</button>
    </header>

    <p v-if="error" class="error">{{ error }}</p>

    <section class="layout">
      <aside class="sidebar">
        <DataOverview :summary="summary" :loading="loading" />
        <ToolSearchPanel @search="handleSearch" />
      </aside>

      <AssistantPanel :search-result="searchResult" />

      <SourcePanel :summary="summary" :search-result="searchResult" />
    </section>
  </main>
</template>
