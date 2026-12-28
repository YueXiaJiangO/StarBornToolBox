# 第 2 步完整教程：Vue 调用 FastAPI

这份文档给没有实际 Web 开发经验的人看。你会 Python/C++/Java 基础，但没有做过完整项目，所以这里不只贴代码，也解释“每个文件为什么存在、每行在干什么、数据怎么流动”。

## 1. 这一步的目标

完成下面这条链路：

```text
浏览器里的 Vue 页面
  → axios.get('/api/health')
  → Vite 开发服务器代理
  → FastAPI 的 /api/health
  → 返回 {"OK": true}
  → Vue 把结果显示到页面
```

最后页面上能看到：

- 后端状态：后端正常
- 一个表格，显示 /api/catalog 返回的两条测试数据

## 2. 你需要先理解的概念

### Vue 是什么

Vue 是前端框架，负责把数据渲染成 HTML。你可以把它理解为：

```text
数据（health、items）
  → Vue 模板
  → 浏览器页面
```

数据变了，页面会自动更新。这叫做“响应式”。

### FastAPI 是什么

FastAPI 是 Python 后端框架，负责提供 HTTP API。它不负责页面长什么样，只负责：

```text
收到请求 → 执行 Python 函数 → 返回 JSON
```

例如：

```python
@app.get("/api/health")
def health():
    return {"OK": True}
```

意思是：浏览器请求 `GET /api/health` 时，FastAPI 执行 `health()`，返回 JSON。

### Vite 是什么

Vite 是前端开发服务器。运行 `pnpm dev` 后，它会在 `http://localhost:5173` 提供 Vue 页面，并支持热更新。

### 为什么要代理

浏览器页面在 `localhost:5173`，后端在 `127.0.0.1:8765`，端口不同就是不同源。前端直接请求后端可能遇到跨域问题。

最简单的方法：前端只请求相对路径：

```ts
axios.get('/api/health')
```

Vite 发现路径以 `/api` 开头，就把它转发给 `http://127.0.0.1:8765`。浏览器以为自己在请求 5173，所以没有跨域问题。

### 你当前的代理配置为什么错

当前配置里有：

```ts
rewrite: (path) => path.replace(/^\/api/, "")
```

这会把 `/api/health` 改写成 `/health`，后端没有这个路由，所以 404。应该去掉 rewrite。

## 3. 文件之间的分工

```text
backend/app/main.py         后端 API
frontend/vite.config.ts     前端开发服务器和 /api 代理
frontend/src/main.ts        Vue 程序入口
frontend/src/App.vue        页面组件：脚本 + 模板
frontend/package.json       前端依赖清单
```

## 4. 第一步：修正 vite.config.ts

文件：`F:\StarBornToolBox\frontend\vite.config.ts`

完整内容：

```ts
import vue from '@vitejs/plugin-vue'
import { defineConfig } from 'vite'

export default defineConfig({
  server: {
    proxy: {
      '/api': {
        target: 'http://127.0.0.1:8765',
        changeOrigin: true,
      },
    },
  },
  plugins: [vue()],
})
```

逐行解释：

- `import vue from '@vitejs/plugin-vue'`：导入 Vue 插件，让 Vite 能理解 .vue 文件。
- `import { defineConfig } from 'vite'`：导入 Vite 的配置类型辅助函数。
- `export default defineConfig({ ... })`：导出 Vite 配置。
- `server.proxy`：开发服务器代理配置。
- `'/api'`：所有以 /api 开头的请求走代理。
- `target`：转发到 FastAPI 地址。
- `changeOrigin: true`：修改请求头里的 Host，适配本地代理。
- `plugins: [vue()]`：启用 Vue 插件。
- 这里故意不写 `rewrite`，因为后端路由本身就有 /api 前缀。

## 5. 第二步：安装前端依赖

在 `F:\StarBornToolBox\frontend` 运行：

```powershell
pnpm add element-plus @element-plus/icons-vue pinia vue-router axios echarts
```

本次第 2 步只用到 `axios` 和 `element-plus`，其他先装好，后面再用。

## 6. 第三步：main.ts 引入 Element Plus

文件：`frontend\src\main.ts`

完整内容：

```ts
import { createApp } from 'vue'
import ElementPlus from 'element-plus'
import 'element-plus/dist/index.css'
import './style.css'
import App from './App.vue'

createApp(App).use(ElementPlus).mount('#app')
```

逐行解释：

- `createApp`：Vue 的函数，用来创建前端应用。
- `import ElementPlus`：导入 Element Plus 组件库。
- `import 'element-plus/dist/index.css'`：导入 Element Plus 样式；不导入时组件可能没有样子。
- `import './style.css'`：导入项目自己的全局样式。
- `import App from './App.vue'`：导入根组件。
- `createApp(App)`：用 App 作为根组件创建应用。
- `.use(ElementPlus)`：注册 Element Plus，模板里才能直接用 el-button、el-table。
- `.mount('#app')`：把应用挂到 index.html 里 id 为 app 的 div 上。

## 7. 第四步：App.vue 完整代码

文件：`frontend\src\App.vue`

完整内容：

```vue
<script setup lang="ts">
import { onMounted, ref } from 'vue'
import axios from 'axios'

interface CatalogItem {
  id: number
  name: string
}

const health = ref('未检查')
const items = ref<CatalogItem[]>([])
const loading = ref(false)
const error = ref('')

async function checkHealth() {
  try {
    const { data } = await axios.get('/api/health')
    health.value = data.OK ? '后端正常' : '未知状态'
  } catch (e: any) {
    error.value = e.message
  }
}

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

onMounted(() => {
  checkHealth()
  loadCatalog()
})
</script>

<template>
  <el-container style="padding: 24px">
    <el-space direction="vertical" fill style="width: 100%">
      <el-alert
        :title="`后端状态：${health}`"
        type="success"
        :closable="false"
      />

      <el-alert
        v-if="error"
        :title="error"
        type="error"
        :closable="false"
      />

      <el-button type="primary" @click="loadCatalog">
        刷新目录
      </el-button>

      <el-table
        v-loading="loading"
        :data="items"
        border
        style="width: 100%"
      >
        <el-table-column prop="id" label="ID" width="100" />
        <el-table-column prop="name" label="名称" />
      </el-table>
    </el-space>
  </el-container>
</template>
```

实际代码中的 :title 使用反引号模板字符串：

```vue
:title="`后端状态：${health}`"
```

### script 部分逐行解释

```ts
<script setup lang="ts">
```

- `<script setup>`：Vue 的简化写法。里面声明的变量和函数，模板可以直接使用。
- `lang="ts"`：这一段使用 TypeScript。
- TypeScript 可以理解为“带类型检查的 JavaScript”。类型检查只发生在开发阶段，不影响浏览器运行。

```ts
import { onMounted, ref } from 'vue'
```

- `onMounted`：Vue 生命周期函数。组件显示到页面后执行一次。
- `ref`：创建一个响应式数据。

```ts
import axios from 'axios'
```

- axios 是 HTTP 请求库，用来发 GET/POST 请求。
- 这里请求的是 `/api/health`，不是 `http://127.0.0.1:8765/api/health`，所以会经过 Vite 代理。

```ts
interface CatalogItem {
  id: number
  name: string
}
```

- 只是 TypeScript 的类型定义，告诉编辑器 items 里每个元素有 id 和 name。
- 它不会生成任何运行时代码，也不会改变接口返回的数据。

```ts
const health = ref('未检查')
const items = ref<CatalogItem[]>([])
const loading = ref(false)
const error = ref('')
```

- `ref('未检查')`：创建一个响应式字符串，初始值是“未检查”。
- `ref<CatalogItem[]>([])`：创建一个响应式数组，初始为空数组。
- `loading`：是否正在加载，用来显示表格加载动画。
- `error`：保存错误信息。

在 script 中访问 ref 的值要写 `health.value`；在 template 里 Vue 会自动解包，所以直接写 `health`。

### checkHealth 函数

```ts
async function checkHealth() {
  try {
    const { data } = await axios.get('/api/health')
    health.value = data.OK ? '后端正常' : '未知状态'
  } catch (e: any) {
    error.value = e.message
  }
}
```

- `async`：函数里有异步请求，所以标记为异步函数。
- `await axios.get('/api/health')`：等待后端返回。
- `const { data } = ...`：从 axios 返回对象中解构出 data，也就是 JSON 响应体。
- `data.OK ? '后端正常' : '未知状态'`：三元表达式。OK 为真就显示“后端正常”，否则显示“未知状态”。
- `catch (e: any)`：如果网络错误/后端没启动，就捕获错误。
- `e.message`：错误文字，例如 Network Error。

### loadCatalog 函数

```ts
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
```

- 请求前：`loading.value = true`，表格显示加载动画。
- 清空错误：`error.value = ''`。
- 请求 `/api/catalog`。
- `items.value = data.items`：把后端返回的数组放进 items，Vue 自动刷新表格。
- 失败：写入 error。
- `finally`：不管成功失败都执行，关闭 loading。

### onMounted

```ts
onMounted(() => {
  checkHealth()
  loadCatalog()
})
```

- 组件第一次显示到页面上之后，自动执行这两个请求。
- 所以页面一打开就会看到状态和表格，不需要手动点击。
- 刷新按钮可以再次执行 `loadCatalog`。

### template 部分逐行解释

```vue
<template>
  <el-container style="padding: 24px">
    <el-space direction="vertical" fill style="width: 100%">
```

- `<template>`：Vue 的模板部分，写 HTML。
- `<el-container>`：Element Plus 布局容器。
- `style="padding: 24px"`：样式，四周留白 24 像素。
- `<el-space direction="vertical"`：让子元素垂直排列。
- `fill`：占满交叉轴宽度。
- `style="width: 100%"`：宽度占满。

```vue
      <el-alert
        :title="`后端状态：${health}`"
        type="success"
        :closable="false"
      />
```

- `<el-alert>`：提示条组件。
- `:title`：动态绑定 title，值是一个 JS 表达式。
- `:closable="false"`：不显示关闭按钮。

```vue
      <el-alert
        v-if="error"
        :title="error"
        type="error"
        :closable="false"
      />
```

- `v-if="error"`：只有 error 有内容时才显示这个提示条。
- `type="error"`：红色错误样式。

```vue
      <el-button type="primary" @click="loadCatalog">
        刷新目录
      </el-button>
```

- `<el-button>`：按钮组件。
- `type="primary"`：主要按钮样式。
- ```click="loadCatalog"`：点击时调用 loadCatalog 函数。
- 注意 `loadCatalog` 后面没有括号，表示把函数传进去，点击时才执行。

```vue
      <el-table
        v-loading="loading"
        :data="items"
        border
        style="width: 100%"
      >
```

- `v-loading="loading"`：loading 为 true 时显示加载遮罩。
- `:data="items"`：把 items 数组作为表格数据。
- `border`：显示边框。
- `style="width: 100%"`：表格占满宽度。

```vue
        <el-table-column prop="id" label="ID" width="100" />
        <el-table-column prop="name" label="名称" />
```

- `el-table-column`：表格列。
- `prop="id"`：从每行对象的 id 字段取值。
- `label="ID"`：表头显示 ID。
- `width="100"`：列宽 100 像素。
- 第二列显示 name。

## 8. 后端 main.py 对应代码

文件：`backend\app\main.py`

```python
from fastapi import FastAPI

app = FastAPI(title="StarBornToolBox")

@app.get("/")
async def root():
    return {"message": "StarBornToolBox backend is running"}

@app.get("/api/health")
def health():
    return {"OK": True}

@app.get("/api/catalog")
def catalog():
    return {
        "items": [
            {"id": 1, "name": "Test Project1"},
            {"id": 2, "name": "Test Project2"},
        ]
    }
```

解释：

- `app = FastAPI(...)`：创建后端应用。
- `@app.get("/api/health")`：注册 GET 路由。
- `return {"OK": True}`：FastAPI 自动转成 JSON 返回。
- 前端 `axios.get('/api/health')` 的 `data` 就是 `{"OK": true}`。
- `/api/catalog` 返回 `{"items": [...]}`，前端 `data.items` 就拿到数组。

## 9. 运行方式

终端 1：后端

```powershell
cd F:\StarBornToolBox
uv run uvicorn backend.app.main:app --reload --port 8765
```

终端 2：前端

```powershell
cd F:\StarBornToolBox\frontend
pnpm dev
```

浏览器打开 Vite 输出的地址，一般是：

```text
http://localhost:5173
```

验证：

```text
后端健康检查：http://127.0.0.1:8765/api/health
接口文档：http://127.0.0.1:8765/docs
前端页面：http://localhost:5173
```

## 10. 常见错误

### 页面显示 404

检查：

1. 后端是否在 8765 端口启动。
2. `vite.config.ts` 里是否还保留了 `rewrite`。
3. 浏览器请求是不是 `/api/health`，而不是 `/health`。
4. 有没有两个 `/api` 代理规则冲突。

### 页面显示 Network Error

通常是后端没启动，或者端口不是 8765。

### 页面显示 Unknown custom element: el-table

没有在 `main.ts` 引入 Element Plus 或没有 `.use(ElementPlus)`。

### 样式很丑/没有样式

没有引入：

```ts
import 'element-plus/dist/index.css'
```

### 直接写 http://127.0.0.1:8765/api/health 可以，但页面里不行

页面里应该写相对路径 `/api/health`，交给 Vite 代理；直连需要后端 CORS 配置。

## 11. 这一步结束后你该会什么

完成这一步，你应该能解释：

- Vue 的 `ref` 是什么
- `<script setup>` 和 `<template>` 的关系
- axios 的 `get` 返回什么
- `async/await` 在等什么
- `try/catch/finally` 的作用
- Vite 代理为什么能解决跨域
- Element Plus 组件如何在模板里使用

## 12. 下一步

第 2 步完成后，不要立刻做游戏同步。下一步做：

1. 把测试数组换成真实数据文件 `data/catalog.json`
2. FastAPI 读取 JSON 并返回
3. 前端加搜索框和筛选
4. 加 Element Plus 的输入框、下拉框、分页
5. 再学 Vue Router 和 Pinia

参考文档：

- Vue 快速开始：https://cn.vuejs.org/guide/quick-start.html
- Vue 响应式基础：https://cn.vuejs.org/guide/essentials/reactivity-fundamentals.html
- Element Plus 快速开始：https://element-plus.org/zh-CN/guide/quickstart.html
- Element Plus Table：https://element-plus.org/zh-CN/component/table.html
- Vite 代理：https://vite.dev/config/server-options.html#server-proxy
- Axios：https://axios-http.com/docs/intro
