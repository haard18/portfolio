import { resolve } from "node:path"
import { defineConfig } from "vite"

// Multi-page build: the desk (index) and the résumé page both ship in dist/.
export default defineConfig({
  build: {
    rollupOptions: {
      input: {
        main: resolve(__dirname, "index.html"),
        resume: resolve(__dirname, "resume.html"),
      },
    },
  },
})
