# ---------- Config ----------
PYTHON := python
RAW_DIR := results/raw
FIG_DIR := results/figures

# 以模块方式运行，避免相对导入问题
SIM_MOD := src.simulation
SUM_MOD := src.summarize
PLOT_MOD := src.plot_results

# ---------- Phony ----------
.PHONY: all help simulate analyze figures clean test dirs

# 一键全流程
all: simulate analyze figures

help:
	@echo "Make targets:"
	@echo "  make all        - run simulate + analyze + figures"
	@echo "  make simulate   - run simulations and save raw results"
	@echo "  make analyze    - process raw results and generate summary"
	@echo "  make figures    - create all visualizations"
	@echo "  make clean      - remove generated files"
	@echo "  make test       - run smoke tests (if pytest exists)"

# 目录
dirs:
	@mkdir -p $(RAW_DIR) $(FIG_DIR)

# 1) 跑模拟 → results/raw/estimates.csv
simulate: dirs
	$(PYTHON) -m $(SIM_MOD)

# 2) 汇总指标 → results/raw/summary.csv
analyze: dirs
	$(PYTHON) -m $(SUM_MOD)

# 3) 画图 → results/figures/*.png
figures: dirs
	$(PYTHON) -m $(PLOT_MOD)

# 4) 清理
clean:
	@rm -f $(RAW_DIR)/*.csv
	@rm -f $(FIG_DIR)/*.png
	@echo "Cleaned outputs."

# 5) 测试（可选）
test:
	@if command -v pytest >/dev/null 2>&1; then \
		pytest -q; \
	else \
		echo "pytest not found; skipping tests."; \
	fi
