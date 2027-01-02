<script setup lang="ts">
  // 子组件不直接改父组件的数据：输入变化后 emit 出去，父组件用 v-model:xxx 接收
  // （v-model:xxx 会自动对应这里的 update:xxx 事件，所以模板里要手写 :model-value + @update）
  const emit = defineEmits<{
    'update:keyword': [value: string];
    'update:selectedRole': [value: string]
  }>()
  //接收参数并给出数据类型
  defineProps<{
  keyword?: string
  selectedRole?: string
  roleOption: string[]
  }>()

</script>

<template>
  <div class="filter">
    <el-input 
      :model-value="keyword"
      @update:model-value="emit('update:keyword', $event as string)"
      placeholder="搜索编号 / 名称 / 工种 / 标签"
    />
    <el-select
      :model-value="selectedRole"
      placeholder="战斗定位"
      @update:model-value="emit('update:selectedRole', $event as string)"
      >
      <el-option label="全部" value="" />
      <el-option
        v-for="r in roleOption"
        :key="r"
        :label="r"
        :value="r"
      />
    </el-select>
  </div>
</template>