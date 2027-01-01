<script setup lang="ts">
  import { onMounted, ref } from 'vue';
  import axios from 'axios';
  
  // 定义响应式变量
  const health = ref('未检查') // 后端健康状态
  const error = ref('') // 错误信息
  
  // 定义异步函数检查后端健康状态
  async function checkHealth() {
    try {
      const { data } = await axios.get('/api/health') 
      health.value = data.OK ? '后端正常' : '后端异常'
    } catch (e: any) {
      error.value = e.message
    }
  }
  
  // 在组件挂载时调用检查健康状态的函数
  onMounted(() => {
    checkHealth()
  })
</script>

<template>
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
</template>