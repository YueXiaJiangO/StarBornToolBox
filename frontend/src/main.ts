//Vue 程序入口
import { createApp } from 'vue'
import { createPinia } from 'pinia'
// 引入 Element Plus UI 库 https://element-plus.org/zh-CN/guide/quickstart.html
import ElementPlus from 'element-plus' 
import 'element-plus/dist/index.css'
import './style.css'
// @ts-ignore - Vite's vue-tsc setup provides the Vue component declarations at runtime.
import App from './App.vue'

const app = createApp(App)

app.use(ElementPlus)
app.use(createPinia())
app.mount('#app')