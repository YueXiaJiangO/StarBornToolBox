import { defineStore } from "pinia";
import { computed, ref } from 'vue'
import axios from 'axios'
import type { CatalogItem } from "../types";

export const useCatalogStore = defineStore('catalog', () => {
    const items = ref<CatalogItem[]>([]) // 目录项列表
    const loading = ref(false) // 加载状态
    const error = ref('') // 错误信息
    const keyWord = ref('') // 搜索关键字
    const selectedRole = ref('') // 战斗定位筛选
    const selectedItem = ref<CatalogItem | null>(null) // 选择暂存
    const roleOption = computed(() => {
        const roles = new Set(items.value.map(item => item.role).filter(Boolean))
        return [...roles]
      })
    // 定义计算属性，根据关键字过滤目录项
    const filteredItems = computed(() =>
        items.value.filter(item => {
          const text = [
            item.dex_num,
            item.name,
            item.role,
            item.stage,
            item.homestead_job,
            item.race,
            item.size,
            item.riding,         
            item.diff_color,
            item.battle_tag,
          ].join(' ').toLowerCase()
    
          const matchKeyword = text.includes(keyWord.value.toLocaleLowerCase())
          const matchRole = !selectedRole.value || item.role === selectedRole.value
    
          return matchKeyword && matchRole
        })
    )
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
        return {
        items,
        loading,
        error,
        keyWord,
        selectedRole,
        selectedItem,
        roleOption,
        filteredItems,
        loadCatalog,
        selectItem
    }
})