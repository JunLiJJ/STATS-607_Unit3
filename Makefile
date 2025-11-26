# ============================================================================
# Unit 3 High-Performance Simulation Study - Makefile
# ============================================================================

PYTHON := python
SRC_DIR := src
RESULTS_DIR := results
DOCS_DIR := docs

.PHONY: all help profile complexity benchmark parallel stability-check \
        test clean dirs

# ============================================================================
# Default target
# ============================================================================
all: profile complexity benchmark

# ============================================================================
# Help
# ============================================================================
help:
	@echo "Unit 3 High-Performance Simulation Study"
	@echo "========================================="
	@echo ""
	@echo "Profiling and Analysis:"
	@echo "  make profile         - Run profiling on representative simulation"
	@echo "  make complexity      - Run computational complexity analysis (timing vs n)"
	@echo "  make stability-check - Check for warnings/convergence issues across conditions"
	@echo ""
	@echo "Performance Comparison:"
	@echo "  make benchmark       - Run timing comparison: baseline vs optimized"
	@echo ""
	@echo "Testing:"
	@echo "  make test            - Run regression tests to verify correctness"
	@echo ""
	@echo "Utilities:"
	@echo "  make clean           - Remove generated files"
	@echo "  make dirs            - Create output directories"
	@echo ""
	@echo "Full Pipeline:"
	@echo "  make all             - Run profile + complexity + benchmark"

# ============================================================================
# Create directories
# ============================================================================
dirs:
	@mkdir -p $(RESULTS_DIR)/raw $(RESULTS_DIR)/figures $(DOCS_DIR)

# ============================================================================
# Profiling and Analysis Targets
# ============================================================================

# Run profiling on representative simulation
profile: dirs
	@echo "Running baseline profiling..."
	$(PYTHON) $(SRC_DIR)/profile_baseline.py

# Run computational complexity analysis (timing vs n)
complexity: dirs
	@echo "Running complexity analysis..."
	$(PYTHON) $(SRC_DIR)/complexity_analysis.py

# Check for warnings/convergence issues across conditions
stability-check: dirs
	@echo "Running stability check..."
	$(PYTHON) $(SRC_DIR)/stability_check.py

# ============================================================================
# Performance Comparison
# ============================================================================

# Run timing comparison: baseline vs optimized
benchmark: dirs
	@echo "Running benchmark comparison..."
	$(PYTHON) $(SRC_DIR)/benchmark.py

# Run complexity comparison visualization (baseline vs optimized)
complexity-compare: dirs
	@echo "Running complexity comparison..."
	$(PYTHON) $(SRC_DIR)/complexity_comparison.py

# ============================================================================
# Testing
# ============================================================================

# Run regression tests
test: dirs
	@echo "Running regression tests..."
	$(PYTHON) -m pytest tests/test_regression.py -v

# ============================================================================
# Cleanup
# ============================================================================
clean:
	@rm -f $(RESULTS_DIR)/raw/*.csv
	@rm -f $(RESULTS_DIR)/figures/*.png
	@find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	@echo "Cleaned generated files."
