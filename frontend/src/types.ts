// 与后端 /api/catalog 返回的 JSON 字段一一对应（即 data/catalog/catalog.json 里每条记录的 key）
export interface CatalogItem {
    id: number;
    dex_num: string;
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

export interface DishIngredient {
    name: string;
    qty: number;
    unitPrice: number
}
export interface Dish {
    id: string;
    name: string;
    quality: number;
    sellPrice: number;
    recipe: DishIngredient[]
}