# Resultados de exemplo — registro histórico

Execução dos dois pipelines com `code/data/01-01-2027-claude-opus-5_6/1-monkey-test/gt.stl` (GT) e `code/data/01-01-2027-claude-opus-5_6/1-monkey-test/mod.stl` (RM), em CPU.

- **Alinhamento:** ignorado. O MSE normalizado antes do alinhamento (**0,0000730103**) ficou abaixo do limiar (**0,0001**).
- **Diagonal da caixa delimitadora da GT:** **3,77537 unidades STL**. O formato STL não registra a unidade física.
- **Vistas:** **100** avaliadas, com imagens salvas das vistas **1, 33 e 66**.

## Métricas geométricas

| Métrica | Resultado normalizado | Resultado nas unidades originais da GT |
| --- | ---: | ---: |
| MSE simétrico antes do alinhamento | 0,0000730103 | 0,00104065 unidade² |
| MSE simétrico após o alinhamento | 0,0000730103 | 0,00104065 unidade² |
| Chamfer médio | 0,00187183 | 0,00706686 unidade |
| Hausdorff simétrico | 0,0815869 | 0,308021 unidade |
| RMSE simétrico | 0,00854461 | 0,0322591 unidade |

## Métricas perceptuais

Resumo das 100 vistas calculadas:

| Métrica | Mínimo | Mediana | Média | Máximo |
| --- | ---: | ---: | ---: | ---: |
| LPIPS | 0,0995203 | 0,112826 | 0,114771 | 0,138245 |
| PSNR (dB) | 8,94537 | 11,1308 | 10,9587 | 12,6710 |
| SSIM | 0,918553 | 0,930943 | 0,932160 | 0,944466 |

Esses valores dependem da câmera, do enquadramento e das configurações. Compare apenas execuções com os mesmos parâmetros.

## Visualizações geradas

<table>
  <tr>
    <td width="50%" align="center">
      <strong>Render ortográfico da referência (GT)</strong><br>
      <img src="../../code/examples/output/renders/gt_ortho.png" width="100%" alt="Render ortográfico da GT">
    </td>
    <td width="50%" align="center">
      <strong>Render ortográfico da malha avaliada (RM)</strong><br>
      <img src="../../code/examples/output/renders/rm_aligned_ortho.png" width="100%" alt="Render ortográfico da RM">
    </td>
  </tr>
  <tr>
    <td colspan="2" align="center">
      <strong>Heatmap geométrico</strong><br>
      <img src="../../code/examples/output/heatmaps/gt_heatmap_ortho.png" width="50%" alt="Heatmap geométrico">
    </td>
  </tr>
</table>

### Renders multivista da GT e da RM

<table>
  <tr>
    <td width="50%" align="center">
      <strong>Vista 1 — GT</strong><br>
      <img src="../../code/examples/output/renders/gt/gt_view001.png" width="100%" alt="Render da GT na vista 1">
    </td>
    <td width="50%" align="center">
      <strong>Vista 1 — RM</strong><br>
      <img src="../../code/examples/output/renders/rm/rm_view001.png" width="100%" alt="Render da RM na vista 1">
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <strong>Vista 33 — GT</strong><br>
      <img src="../../code/examples/output/renders/gt/gt_view033.png" width="100%" alt="Render da GT na vista 33">
    </td>
    <td width="50%" align="center">
      <strong>Vista 33 — RM</strong><br>
      <img src="../../code/examples/output/renders/rm/rm_view033.png" width="100%" alt="Render da RM na vista 33">
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <strong>Vista 66 — GT</strong><br>
      <img src="../../code/examples/output/renders/gt/gt_view066.png" width="100%" alt="Render da GT na vista 66">
    </td>
    <td width="50%" align="center">
      <strong>Vista 66 — RM</strong><br>
      <img src="../../code/examples/output/renders/rm/rm_view066.png" width="100%" alt="Render da RM na vista 66">
    </td>
  </tr>
</table>

### Comparações perceptuais

Cada imagem mostra GT e RM lado a lado.

<p align="center">
  <strong>Vista 1</strong><br>
  <img src="../../code/examples/output/renders/pairs/pair_view001.png" width="100%" alt="Comparação perceptual da vista 1">
</p>

<p align="center">
  <strong>Vista 33</strong><br>
  <img src="../../code/examples/output/renders/pairs/pair_view033.png" width="100%" alt="Comparação perceptual da vista 33">
</p>

<p align="center">
  <strong>Vista 66</strong><br>
  <img src="../../code/examples/output/renders/pairs/pair_view066.png" width="100%" alt="Comparação perceptual da vista 66">
</p>

## Arquivos de saída

- [`metrics_geometry.csv`](../../code/examples/output/metrics/metrics_geometry.csv): métricas geométricas agregadas.
- [`metrics_perceptual.csv`](../../code/examples/output/metrics/metrics_perceptual.csv): resumo estatístico das métricas por vista.
- [`per_view_metrics.csv`](../../code/examples/output/metrics/per_view_metrics.csv): valores de LPIPS, PSNR e SSIM para cada uma das 100 vistas.
- [`run_metadata.csv`](../../code/examples/output/metrics/run_metadata.csv): parâmetros e caminhos usados na execução perceptual.
- [`aligned/rm_aligned.ply`](../../code/examples/output/aligned/rm_aligned.ply): malha avaliada exportada pelo pipeline geométrico.
- [`heatmaps/gt_heatmap_colored.ply`](../../code/examples/output/heatmaps/gt_heatmap_colored.ply): malha com cores do heatmap.

## Limites deste registro

- **Não é uma validação sistemática.** Malhas deslocadas, redimensionadas, com buracos ou com outras densidades continuam no [plano de validação](../implementation/README.md).
- **CUDA não foi testada.** O ambiente usado tinha PyTorch só para CPU; suas versões estão em [`environment-lock.yml`](../../code/environments/environment-lock.yml).
- Os CSVs guardam os caminhos usados na execução (`data/samples/`). As mesmas malhas estão hoje em `code/data/01-01-2027-claude-opus-5_6/1-monkey-test/`.
