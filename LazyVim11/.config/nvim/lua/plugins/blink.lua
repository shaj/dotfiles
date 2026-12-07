return {
  {
    "saghen/blink.cmp",
    optional = true,
    opts = function(_, opts)
      -- ============================================================
      -- 1. Отключаем автоматический выбор первого элемента
      --    Enter теперь просто переносит строку,
      --    вставка подсказки — по <C-y> (или выбранной вами клавише)
      -- ============================================================
      opts.completion = opts.completion or {}
      opts.completion.list = opts.completion.list or {}
      opts.completion.list.selection = vim.tbl_deep_extend(
        "force",
        opts.completion.list.selection or {},
        {
          preselect = false, -- не выбирать первый элемент автоматически
        }
      )

      -- ============================================================
      -- 2. Переключатель подсказок на <leader>uk
      -- ============================================================
      vim.b.completion = true

      opts.enabled = function()
        return vim.b.completion ~= false
      end

      -- Регистрируем toggle через Snacks (используется в LazyVim)
      -- Если Snacks недоступен — fallback на обычный keymap
      local ok, Snacks = pcall(require, "snacks")
      if ok and Snacks.toggle then
        Snacks.toggle({
          name = "Completion",
          get = function()
            return vim.b.completion ~= false
          end,
          set = function(state)
            vim.b.completion = state
          end,
        }):map("<leader>uk")
      else
        vim.keymap.set("n", "<leader>uk", function()
          vim.b.completion = not vim.b.completion
          vim.notify(
            "Completion: " .. (vim.b.completion and "ON" or "OFF"),
            vim.log.levels.INFO
          )
        end, { desc = "Toggle completion" })
      end

      -- ============================================================
      -- 3. (Опционально) Явная вставка выбранного элемента по <C-y>
      --    Если хотите другую клавишу — поменяйте здесь.
      --    По умолчанию blink уже использует <C-y> для accept,
      --    поэтому этот блок можно оставить как есть или убрать.
      -- ============================================================
      opts.keymap = opts.keymap or {}
      opts.keymap["<C-y>"] = { "accept", "fallback" }

      return opts
    end,
  },
}
