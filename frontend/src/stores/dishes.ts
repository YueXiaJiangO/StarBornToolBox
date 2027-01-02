// 料理试算用的常量数据（M1：只有一道菜；M2 起换成从 data/ 或后端接口读）
import type { Dish } from '../types'

// 臻品暖洋洋炖菜 5★ 原价 5600；原料价 = 各加工品售价
export const dishes: Dish[] = [{
  id: '9001405',
  name: '臻品暖洋洋炖菜',
  quality: 5,
  sellPrice: 5600,
  recipe: [
    { name: '臻品红茄酱', qty: 4, unitPrice: 180 },
    { name: '臻品玉米粉', qty: 2, unitPrice: 45 },
    { name: '臻品狼椒粉', qty: 2, unitPrice: 135 },
    { name: '臻品糖心包菜', qty: 2, unitPrice: 20 },
  ],
}]
