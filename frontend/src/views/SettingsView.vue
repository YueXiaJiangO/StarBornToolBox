<script setup lang="ts">
  import { useSettingsStore } from '../stores/settings';
  import { storeToRefs } from 'pinia';

  const settingsStore = useSettingsStore();
  const { theme } = storeToRefs(settingsStore);
  // value 必须和 store 里的 ThemeMode 一致（英文），label 只是给人看的中文
  const themeOptions = [
    { label: '浅色', value: 'light' },
    { label: '深色', value: 'dark' },
    { label: '跟随系统', value: 'system' }
  ];
</script>

<template>
  <h1>Settings</h1>
  <el-segmented v-model="theme" :options="themeOptions" size="default" />
</template>