<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'

const apiBase = import.meta.env.VITE_API_BASE || 'http://localhost:8000'

const stats = ref([])
const items = ref([])
const loading = ref(false)
const q = ref('')
const lang = ref('')

async function fetchStats() {
  const { data } = await axios.get(`${apiBase}/stats/sentiment`)
  stats.value = data.buckets || []
}

async function search() {
  loading.value = true
  try {
    const payload = { text: q.value, lang: lang.value || null, size: 50 }
    const { data } = await axios.post(`${apiBase}/articles/query`, payload)
    items.value = data.items || []
  } finally {
    loading.value = false
  }
}

async function ingestRSS() {
  loading.value = true
  try {
    await axios.post(`${apiBase}/ingest/rss`)
    await fetchStats()
    await search()
  } finally {
    loading.value = false
  }
}

onMounted(async () => {
  await fetchStats()
  await search()
})
</script>

<template>
  <div style="max-width: 1100px; margin: 24px auto; font-family: system-ui, -apple-system, Segoe UI, Roboto, Helvetica, Arial;">
    <h1>Crypto Sentiment Dashboard (ZH/EN)</h1>

    <div style="display:flex; gap:8px; margin: 16px 0;">
      <input v-model="q" placeholder="Search text..." style="flex:1; padding:8px;"/>
      <select v-model="lang" style="padding:8px;">
        <option value="">All</option>
        <option value="en">EN</option>
        <option value="zh">ZH</option>
      </select>
      <button @click="search" :disabled="loading" style="padding:8px 12px;">Search</button>
      <button @click="ingestRSS" :disabled="loading" style="padding:8px 12px;">Ingest RSS</button>
    </div>

    <h3>Sentiment Stats</h3>
    <ul>
      <li v-for="b in stats" :key="b.key">{{ b.key }}: {{ b.doc_count }}</li>
    </ul>

    <h3 style="margin-top:24px;">Latest Items</h3>
    <div v-if="loading">Loading...</div>
    <div v-else>
      <div v-for="(it, idx) in items" :key="idx" style="border:1px solid #eee; padding:12px; border-radius:12px; margin: 8px 0;">
        <div style="font-weight:700">{{ it.title || '(no title)' }}</div>
        <div style="font-size:12px; color:#666;">{{ it.timestamp }} · {{ it.source }} · {{ it.lang }}</div>
        <div style="margin-top:6px; white-space: pre-line;">{{ it.text }}</div>
        <div style="margin-top:6px; font-size: 12px;">Sentiment: {{ it.sentiment?.label }} ({{ it.sentiment?.score?.toFixed(3) }})</div>
        <div v-if="it.url">
          <a :href="it.url" target="_blank" rel="noreferrer">Open Source</a>
        </div>
      </div>
    </div>
  </div>
</template>

<style>
:root { color-scheme: light dark; }
</style>
