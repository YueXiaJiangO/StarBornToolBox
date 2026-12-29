<script setup lang="ts">
  //页面组件：脚本 + 模板
  import { onMounted, computed,ref } from 'vue';
  import axios from 'axios';

  interface CatalogItem {
    id: number;
    name: string;
    role: string;
    stage: string;
    homestead_job: string;
    race: string;
    size: string;
    riding: string;
    diff_color: string;
    battle_tag: string;
  }

  // 定义响应式变量
  const health = ref('未检查') // 后端健康状态
  const items = ref<CatalogItem[]>([]) // 目录项列表
  const loading = ref(false) // 加载状态
  const error = ref('') // 错误信息
  const keyword = ref('') // 搜索关键字
  const selectedItem = ref<CatalogItem | null>(null)//选择暂存
  const filteredItems = computed(() => // 定义计算属性，根据关键字过滤目录项
    items.value.filter(item => 
      item.id.toString().includes(keyword.value.toString()) ||
      item.name.toLowerCase().includes(keyword.value.toLowerCase()) ||
      item.role.toLowerCase().includes(keyword.value.toLowerCase()) ||
      item.homestead_job.toLowerCase().includes(keyword.value.toLowerCase()) ||
      item.battle_tag.toLowerCase().includes(keyword.value.toLowerCase())
    )
  )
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

  //定义函数选择物品
  function selectItem(row: CatalogItem) {
    selectedItem.value = row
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
      <el-input v-model="keyword" placeholder="搜索名称" />
      <el-table
        v-loading="loading"
        :data="filteredItems"
        border
        style="width: 100%"
        @row-click="selectItem"
        >
        <el-table-column prop="id" label="ID" width="100"/>
        <el-table-column prop="name" label="名称"/>
        <el-table-column prop="role" label="战斗定位"/>
        <el-table-column prop="homestead_job" label="家园工种"/>
        <el-table-column prop="battle_tag" label="对决标签"/>
      </el-table>
      <el-descriptions 
        v-if="selectedItem"
        title="奇波详情"
        direction="vertical"
        border
        style="margin-top: 20xp"
      >
        <el-descriptions-item >{{ selectedItem.name }}</el-descriptions-item>
        <el-descriptions-item label="战斗定位">{{ selectedItem.role }}</el-descriptions-item>
        <el-descriptions-item label="阶段">{{ selectedItem.stage }}</el-descriptions-item>
        <el-descriptions-item label="家园工种">{{ selectedItem.homestead_job }}</el-descriptions-item>
        <el-descriptions-item label="种族">{{ selectedItem.race }}</el-descriptions-item>
        <el-descriptions-item label="体型">{{ selectedItem.size }}</el-descriptions-item>
        <el-descriptions-item label="骑乘类型">{{ selectedItem.riding }}</el-descriptions-item>
        <el-descriptions-item label="异色">{{ selectedItem.diff_color }}</el-descriptions-item>
        <el-descriptions-item label="对决标签">{{ selectedItem.battle_tag }}</el-descriptions-item>
      </el-descriptions>
    </el-space>
  </el-container>
</template>
