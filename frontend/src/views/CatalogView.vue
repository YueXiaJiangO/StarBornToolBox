<script setup lang="ts">
  //页面组件：脚本 + 模板
  import { onMounted } from 'vue';
  import { useCatalogStore } from '../stores/catalog';
  import { storeToRefs } from 'pinia';
  import CatalogFilters from '../components/CatalogFilters.vue';
  import CatalogTable from '../components/CatalogTable.vue';
  import CatalogDetail from '../components/CatalogDetail.vue';
  const catalogStore = useCatalogStore()
  // storeToRefs 解构出来的仍是 ref，保持响应性；模板里 v-model 改它们就是直接改 store
  const { 
    loading,
    keyWord,
    selectedRole,
    selectedItem,
    roleOption,
    filteredItems
  } = storeToRefs(catalogStore)
  // 进入页面时加载（每次从别的页切回图鉴都会重新请求一次）
  onMounted(() => {
    catalogStore.loadCatalog()
  })
</script>

<template>
  <div class="catalog">
    <el-button type="primary" @click="catalogStore.loadCatalog">
      刷新目录
    </el-button>

    <CatalogFilters
      v-model:keyword="keyWord" 
      v-model:selected-role="selectedRole" 
      :role-option="roleOption"
    />

    <CatalogTable
      :items="filteredItems"
      :loading="loading"
      @select-item="catalogStore.selectItem"
    />

    <CatalogDetail
      :selected-item="selectedItem"
    />
  </div>
</template>

<style scoped>
  .catalog {
    display: flex;
    flex-direction: column;
    gap: 16px;
    margin: 0;
  }
</style>