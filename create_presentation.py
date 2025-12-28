from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

# Create presentation
prs = Presentation()
prs.slide_width = Inches(10)
prs.slide_height = Inches(7.5)

def add_title_slide(prs, title, subtitle):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(0, 102, 204)
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.5), Inches(9), Inches(1.5))
    title_frame = title_box.text_frame
    title_frame.text = title
    title_frame.paragraphs[0].font.size = Pt(54)
    title_frame.paragraphs[0].font.bold = True
    title_frame.paragraphs[0].font.color.rgb = RGBColor(255, 255, 255)
    
    subtitle_box = slide.shapes.add_textbox(Inches(0.5), Inches(4), Inches(9), Inches(2))
    subtitle_frame = subtitle_box.text_frame
    subtitle_frame.word_wrap = True
    subtitle_frame.text = subtitle
    subtitle_frame.paragraphs[0].font.size = Pt(28)
    subtitle_frame.paragraphs[0].font.color.rgb = RGBColor(255, 255, 255)

def add_content_slide(prs, title, content_list):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    background = slide.background
    fill = background.fill
    fill.solid()
    fill.fore_color.rgb = RGBColor(255, 255, 255)
    
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.4), Inches(9), Inches(0.8))
    title_frame = title_box.text_frame
    title_frame.text = title
    title_frame.paragraphs[0].font.size = Pt(44)
    title_frame.paragraphs[0].font.bold = True
    title_frame.paragraphs[0].font.color.rgb = RGBColor(0, 102, 204)
    
    line = slide.shapes.add_shape(1, Inches(0.5), Inches(1.3), Inches(9), Inches(0))
    line.line.color.rgb = RGBColor(0, 102, 204)
    line.line.width = Pt(3)
    
    content_box = slide.shapes.add_textbox(Inches(0.8), Inches(1.7), Inches(8.4), Inches(5.3))
    text_frame = content_box.text_frame
    text_frame.word_wrap = True
    
    for i, item in enumerate(content_list):
        if i > 0:
            text_frame.add_paragraph()
        p = text_frame.paragraphs[i]
        p.text = item
        p.font.size = Pt(22)
        p.font.color.rgb = RGBColor(0, 0, 0)
        p.space_before = Pt(6)
        p.space_after = Pt(6)

# Slide 1
add_title_slide(prs, 'Respiratory Abnormality Detection', 'Multi-Modal Physiological Signal Analysis')

# Slide 2
add_content_slide(prs, '1. Project Overview', [
    '• Project Title: Respiratory Abnormality Classification System',
    '',
    '• Problem Statement: Identifying respiratory abnormalities from physiological signals for early clinical intervention',
    '',
    '• Motivation: Respiratory dysfunction can indicate serious health complications',
    '',
    '• Project Objectives:',
    '  - Process multi-modal biomedical signals (Respiratory, PPG, ECG)',
    '  - Extract comprehensive features (101 features)',
    '  - Build accurate classification models',
    '  - Achieve subject-independent generalization (LOSO)'
])

# Slide 3
add_content_slide(prs, '2. Literature Review', [
    '• Existing Studies:',
    '  - Signal processing techniques in respiratory analysis',
    '  - Machine learning for biomedical signal classification',
    '  - Cross-validation strategies for medical applications',
    '',
    '• Gaps Identified:',
    '  - Limited subject-independent validation approaches',
    '  - Need for comprehensive multi-modal analysis',
    '',
    '• Why This Approach:',
    '  - LOSO ensures clinical applicability',
    '  - Multi-modal fusion improves robustness'
])

# Slide 4
add_content_slide(prs, '3. Methodology: Data & Technologies', [
    '• Dataset: BIDMC PPG and Respiration Dataset',
    '  - Multiple subjects with simultaneous signals',
    '  - Respiratory ground truth annotations',
    '  - Diverse clinical presentations',
    '',
    '• Technologies & Tools:',
    '  - Python 3.8+, scikit-learn, scipy',
    '  - Signal processing: filtering, feature extraction',
    '  - ML frameworks: Random Forest, Gradient Boosting, SVM',
    '  - Validation: 10-fold Stratified CV + LOSO'
])

# Slide 5
add_content_slide(prs, '3. Methodology: Workflow & Architecture', [
    '• Data Preprocessing:',
    '  1. Signal acquisition from BIDMC dataset',
    '  2. Artifact removal and normalization',
    '  3. Respiratory rate classification (Normal vs Abnormal)',
    '',
    '• Feature Extraction:',
    '  - Time-domain: statistics, distribution metrics',
    '  - Frequency-domain: spectral analysis',
    '  - Signal-specific features: breath rate, dynamics',
    '',
    '• Model Pipeline: Train multiple classifiers in parallel'
])

# Slide 6
add_content_slide(prs, '4. Results & Findings: Performance Metrics', [
    '• LOSO Cross-Validation (Subject-Independent):',
    '  - Random Forest: 94.3% accuracy [89.2%-99.4% CI]',
    '  - Gradient Boosting: 88.7% accuracy',
    '  - Extra Trees: 90.6% accuracy',
    '',
    '• 10-Fold Stratified CV:',
    '  - Gradient Boosting: 94.2% accuracy, ROC AUC 0.962',
    '  - Random Forest: 93.8% accuracy, ROC AUC 0.983',
    '',
    '• Clinical Metrics:',
    '  - Sensitivity: 92.6% | Specificity: 96.2%'
])

# Slide 7
add_content_slide(prs, '4. Results & Findings: Analysis', [
    '• Feature Importance:',
    '  - Top predictive features identified',
    '  - Respiratory rate is primary indicator',
    '',
    '• Classification Results:',
    '  - Confusion matrices for all models',
    '  - ROC curves show excellent discrimination',
    '',
    '• Error Analysis:',
    '  - Type I/II error rates quantified',
    '  - Power analysis confirms robustness',
    '  - Subject-wise validation documented'
])

# Slide 8
add_content_slide(prs, '5. Conclusion & Summary', [
    '• Key Achievements:',
    '  - Achieved 94.3% LOSO accuracy',
    '  - Developed robust multi-modal signal processing pipeline',
    '  - Generated clinically interpretable results',
    '',
    '• System Performance:',
    '  - Excellent sensitivity and specificity',
    '  - Statistical confidence validated',
    '  - Model persistence enabled for deployment'
])

# Slide 9
add_content_slide(prs, '5. Limitations & Future Work', [
    '• Limitations:',
    '  - Dataset size (finite subject pool)',
    '  - Signal quality variations',
    '',
    '• Future Enhancements:',
    '  - Expand to larger multi-center datasets',
    '  - Implement deep learning architectures (CNN, LSTM)',
    '  - Deploy real-time monitoring system',
    '  - Clinical validation in hospital settings'
])

# Slide 10
add_content_slide(prs, 'References', [
    '[1] BIDMC PPG and Respiration Dataset, Physionet',
    '',
    '[2] Signal Processing in Medicine - IEEE Transactions',
    '',
    '[3] ML Classification Methods - ACM Computing Surveys',
    '',
    '[4] LOSO Validation - International Conference on MICCAI',
    '',
    '[5] Statistical Methods in Clinical Trials - Nature Medicine'
])

# Save
prs.save('Respiratory_Abnormality_Detection_Presentation.pptx')
print('[SUCCESS] Presentation created successfully!')
print('[SUCCESS] File: Respiratory_Abnormality_Detection_Presentation.pptx')
print('[SUCCESS] Total Slides: 10')
