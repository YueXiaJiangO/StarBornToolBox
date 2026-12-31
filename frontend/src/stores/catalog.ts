import { defineStore } from "pinia";
import { ref } from 'vue'
import type { CatalogItem } from "../types";

export const useCatalogStore = defineStore('catalog', () => {
    const keyword = ref('')
    const selectedRole = ref('')
    const selectedItem = ref<CatalogItem | null>(null)

    return {
        keyword,
        selectedRole,
        selectedItem,
    }
})