import { createRouter, createWebHashHistory } from 'vue-router'

// 路由表：页面组件都用 () => import() 懒加载，访问到哪个页面才下载谁的代码
export const router = createRouter({
    // hash 模式（地址带 #）：刷新页面和静态托管时不需要服务端回退配置
    history: createWebHashHistory(),
    routes: [
        { path: '/', name: 'home', component: () => import('../views/HomeView.vue') },
        { path: '/catalog', name: 'catalog', component: () => import('../views/CatalogView.vue') },
        { path: '/calculator', name: 'calculator', component: () => import('../views/CalculatorView.vue') },
        { path: '/settings', name: 'settings', component: () => import('../views/SettingsView.vue') },
        { path: '/:pathMatch(.*)*', redirect: '/' },
    ]
})            