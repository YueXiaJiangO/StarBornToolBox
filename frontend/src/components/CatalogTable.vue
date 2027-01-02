<script setup lang="ts">
  import type { CatalogItem } from '../types'
  // 点击某一行时把整行数据交给父组件，父组件据此更新详情卡片
  const emit = defineEmits<{
    selectItem: [row: CatalogItem]
  }>()
  defineProps<{
    items?: CatalogItem[]
    loading?: boolean
  }>()
</script>

<template>
  <el-table
    v-loading="loading"
    :data="items"
    height="300"
    border
    style="width: 100%"
    @row-click="(row: CatalogItem) => emit('selectItem', row)"
    >
    <el-table-column prop="dex_num" label="图鉴编号" width="100"/>
    <el-table-column prop="name" label="名称"/>
    <el-table-column prop="role" label="战斗定位"/>
    <el-table-column prop="homestead_job" label="家园工种"/>
    <el-table-column prop="battle_tag" label="对决标签"/>
  </el-table>
</template>