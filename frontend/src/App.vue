<script setup lang="ts">
  //页面组件：脚本 + 模板
  import { onMounted, ref } from 'vue';
  import axios from 'axios';

  interface CatalogItem {
    id: number;
    name: string;
  }
  //data
  const Health = ref('未检查')
  const items = ref<CatalogItem[]>({})
  const loading = ref(false)
  const error = ref('')

  async function checkHealth() {
    try {
      const { data } = await axios.get('/api/health')
      Health.value = data.ok ? '后端正常' : '后端异常'
    } catch (e: any) {
      error.value = e.message
    }
  }
</script>

<template>
  <main>
    <h1>Hello world!</h1>
  </main>
</template>
