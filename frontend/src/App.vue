<script setup lang="ts">
  //页面组件：脚本 + 模板
  import { onMounted, ref } from 'vue';
  import axios from 'axios';

  interface CatalogItem {
    id: number;
    name: string;
  }

  // 定义响应式变量
  const health = ref('未检查') 
  const items = ref<CatalogItem[]>([])
  const loading = ref(false)
  const error = ref('')

  // 定义异步函数检查后端健康状态
  async function checkHealth() {
    try {
      const { data } = await axios.get('/api/health')
      health.value = data.OK ? '后端正常' : '后端异常'
    } catch (e: any) {
      error.value = e.message
    }
  }

  // 定义异步函数加载目录数据
  async function loadCatalog() {
    loading.value = true
    error.value = ''
    try {
      const { data } = await axios.get('/api/catalog')
      items.value = data.items
    } catch (e: any) {
      error.value = e.message
    } finally {
      loading.value = false
    }
  }
  
  // 在组件挂载时调用检查健康状态和加载目录数据的函数
  onMounted(() => {
    checkHealth()
    loadCatalog()
  })
</script>

<template>
  <el-container style="padding: 24px">
    <el-space direction="vertical" fill style="width: 100%">
      
      <el-alert
        :title="'后端状态: ' + health"
        type="success"
        :closable="false"
      />

      <el-alert
        v-if="error"
        :title="'错误: ' + error"
        type="error"
        :closable="false"
      />

      <el-button type="primary" @click="loadCatalog">
        刷新目录
      </el-button>

      <el-table
        v-loading="loading"
        :data="items"
        border
        style="width: 100%"
        >
        <el-table-column prop="id" label="ID" width="100"/>
        <el-table-column prop="name" label="名称"/>
      </el-table>
    </el-space>
  </el-container>
</template>
