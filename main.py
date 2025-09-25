# This entrypoint file to be used in development. Start by reading README.md
import sea_level_predictor
from unittest import main

# Test your function by calling it here
sea_level_predictor.draw_plot()

print('✅ Gráfico sea_level_plot.png generado exitosamente!')
print('🌊 Predicción del nivel del mar hasta 2050 completada')

# Run unit tests automatically
# main(module='test_module', exit=False)
