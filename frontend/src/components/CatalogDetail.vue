<script setup lang="ts">
  import type { CatalogItem } from '../types';
  defineProps<{
    selectedItem?: CatalogItem | null
  }>()
</script>

<template>
  <el-card>
    <el-descriptions 
      v-if="selectedItem"
      title="奇波详情"
      direction="vertical"
      border
      style="margin-top: 20px"
    >
      <el-descriptions-item label="名称">{{ selectedItem.name }}</el-descriptions-item>
      <el-descriptions-item label="战斗定位">{{ selectedItem.role }}</el-descriptions-item>
      <el-descriptions-item label="阶段">{{ selectedItem.stage }}</el-descriptions-item>
      <el-descriptions-item label="家园工种">{{ selectedItem.homestead_job }}</el-descriptions-item>
      <el-descriptions-item label="种族">{{ selectedItem.race }}</el-descriptions-item>
      <el-descriptions-item label="体型">{{ selectedItem.size }}</el-descriptions-item>
      <el-descriptions-item label="骑乘类型">{{ selectedItem.riding }}</el-descriptions-item>
      <el-descriptions-item label="异色">{{ selectedItem.diff_color }}</el-descriptions-item>
      <el-descriptions-item label="对决标签">{{ selectedItem.battle_tag }}</el-descriptions-item>
    </el-descriptions>
  </el-card>
</template>