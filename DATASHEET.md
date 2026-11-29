# Datasheet: Pima Indians Diabetes Dataset

This document follows the "Datasheets for Datasets" framework (Gebru et al., 2018) to promote transparency and accountability in dataset documentation.

## Motivation

### For what purpose was the dataset created?
The dataset was created to study factors contributing to diabetes in a population with a high incidence rate. The goal was to diagnostically predict whether a patient has diabetes based on certain diagnostic measurements.

### Who created the dataset and on behalf of which entity?
The dataset was collected by the National Institute of Diabetes and Digestive and Kidney Diseases (NIDDK) and made available through the UCI Machine Learning Repository.

### Who funded the creation of the dataset?
National Institute of Diabetes and Digestive and Kidney Diseases, part of the U.S. National Institutes of Health.

## Composition

### What do the instances represent?
Each instance represents a female patient of Pima Indian heritage, aged 21 years or older, with various medical measurements and diabetes outcome.

### How many instances are there in total?
768 instances in the complete dataset.

### Does the dataset contain all possible instances?
No. This is a convenience sample of patients who consented to participate in the study.

### What data does each instance consist of?

| Feature | Type | Description | Range | Unit |
|---------|------|-------------|-------|------|
| Pregnancies | Integer | Number of times pregnant | 0-17 | count |
| Glucose | Integer | Plasma glucose concentration (2h oral glucose tolerance test) | 0-199 | mg/dL |
| BloodPressure | Integer | Diastolic blood pressure | 0-122 | mm Hg |
| SkinThickness | Integer | Triceps skin fold thickness | 0-99 | mm |
| Insulin | Integer | 2-hour serum insulin | 0-846 | μU/mL |
| BMI | Float | Body mass index | 0.0-67.1 | kg/m² |
| DiabetesPedigreeFunction | Float | Diabetes pedigree function (genetic influence) | 0.078-2.42 | score |
| Age | Integer | Age in years | 21-81 | years |
| Outcome | Binary | Diabetes diagnosis | 0, 1 | 0=No, 1=Yes |

### Is there a label or target?
Yes. The `Outcome` variable indicates whether the patient has diabetes (1) or not (0).

### Is any information missing?
Yes. Some physiological measurements contain zeros where biological zeros are impossible (e.g., glucose, blood pressure, BMI). These likely represent missing values.

**Missing value analysis:**
- Glucose: 5 zeros (0.65%)
- BloodPressure: 35 zeros (4.56%)
- SkinThickness: 227 zeros (29.56%)
- Insulin: 374 zeros (48.70%)
- BMI: 11 zeros (1.43%)

### Are relationships between individual instances made explicit?
No. Each instance is independent.

### Are there recommended data splits?
No official split is provided. Common practice is 70-80% training, 20-30% testing with stratification on the outcome variable.

### Are there any errors, sources of noise, or redundancies?
- **Zero values**: Likely represent missing data rather than true zeros
- **Measurement errors**: Medical measurements subject to instrument and human error
- **Self-reported data**: Age and pregnancy count may have recall bias
- **No duplicates**: Dataset has been cleaned of exact duplicates

### Is the dataset self-contained?
Yes. All necessary features are included for the prediction task.

## Collection Process

### How was the data associated with each instance acquired?
Medical measurements were collected during diagnostic procedures at medical facilities. Patients underwent physical examinations and laboratory tests.

### What mechanisms or procedures were used to collect the data?
- Clinical examinations by healthcare professionals
- Laboratory blood tests
- Standardized medical instruments
- Patient interviews for demographics

### Who was involved in the data collection process?
Medical professionals and researchers at healthcare facilities associated with NIDDK.

### Over what timeframe was the data collected?
The original study timeframe is not explicitly documented, but the dataset was made public in the 1980s-1990s.

### Were any ethical review processes conducted?
The original study would have required institutional review board (IRB) approval, though specific documentation is not publicly available.

## Preprocessing/Cleaning/Labeling

### Was any preprocessing/cleaning/labeling done?
Yes. The public version has undergone:
1. Anonymization (removal of patient identifiers)
2. Formatting standardization
3. Removal of incomplete records (original dataset had more samples)

### Was the "raw" data saved?
The raw clinical records are not publicly available due to privacy concerns. The UCI version is a cleaned, anonymized subset.

### Is the preprocessing software available?
No preprocessing code from the original data collectors is available.

## Uses

### Has the dataset been used for any tasks already?
Yes, extensively used for:
- Binary classification (diabetes vs. no diabetes)
- Feature importance analysis
- Algorithm comparison benchmarking
- Educational machine learning projects
- Medical informatics research

### Is there a repository that links to any papers or systems that use the dataset?
- UCI Machine Learning Repository
- Kaggle datasets
- Papers With Code
- Hundreds of academic papers and GitHub repositories

### What (other) tasks could the dataset be used for?
- Risk stratification (probability of diabetes)
- Feature engineering research
- Missing data imputation studies
- Interpretable ML demonstrations
- Fairness in ML case studies

### Is there anything about the composition that might impact future uses?
Yes:
1. **Population specificity**: Pima Indian females only
2. **Historical data**: Medical standards have evolved
3. **Missing values**: Requires careful handling
4. **Small sample size**: May limit generalization
5. **Class imbalance**: 65% non-diabetic, 35% diabetic

## Distribution

### Will the dataset be distributed to third parties?
Yes, it is publicly available.

### How is the dataset distributed?
- UCI Machine Learning Repository: https://archive.ics.uci.edu/ml/datasets/diabetes
- Kaggle: https://www.kaggle.com/datasets/uciml/pima-indians-diabetes-database
- Various GitHub repositories
- Python libraries (e.g., can be loaded via sklearn datasets in some versions)

### When was the dataset first distributed?
Approximately 1988-1990 through the UCI Machine Learning Repository.

### Is the dataset distributed under a copyright or IP license?
The dataset is in the public domain and freely available for research and educational purposes.

### Are there any copyrights, patents, or applicable terms of use?
Generally considered public domain. Users should cite the original source.

## Maintenance

### Who is supporting/maintaining the dataset?
UCI Machine Learning Repository maintains the public version.

### How can the owner/curator be contacted?
Through the UCI Machine Learning Repository contact channels.

### Is there an erratum?
Not formally documented, but known issues include:
- Zero values representing missing data
- Potential data entry errors in original collection

### Will the dataset be updated?
No. This is a historical dataset that is no longer being updated with new samples.

### If others want to contribute, is there a mechanism?
No. The original study population and collection protocol are no longer active.

## Legal and Ethical Considerations

### Were any ethical review processes conducted?
Original data collection presumably underwent IRB review in the 1980s, though documentation is not publicly available.

### Does the dataset relate to people?
Yes. Human subjects with medical data.

### Does the dataset identify any subpopulations?
Yes. Specifically Pima Indian females aged 21+.

### Is it possible to identify individuals?
No. The dataset has been fully anonymized with no identifying information.

### Does the dataset contain sensitive information?
Yes. Medical diagnostic information including:
- Diabetes diagnosis
- Body measurements
- Genetic predisposition indicators

### Privacy considerations
- All personally identifiable information removed
- Aggregated to prevent re-identification
- Appropriate for research but requires careful handling in applications
- HIPAA considerations for any derivative clinical applications

## Recommended Citation

```
Dua, D. and Graff, C. (2019). UCI Machine Learning Repository 
[http://archive.ics.uci.edu/ml]. Irvine, CA: University of California, 
School of Information and Computer Science.

Smith, J.W., Everhart, J.E., Dickson, W.C., Knowler, W.C., & Johannes, R.S. (1988). 
Using the ADAP learning algorithm to forecast the onset of diabetes mellitus. 
In Proceedings of the Symposium on Computer Applications and Medical Care (pp. 261--265). 
IEEE Computer Society Press.
```

## References

1. Gebru, T., et al. (2018). Datasheets for Datasets. arXiv:1803.09010
2. UCI Machine Learning Repository: https://archive.ics.uci.edu/ml/datasets/diabetes
3. NIDDK: https://www.niddk.nih.gov/

---

*Last updated: November 2026*
*Framework: Datasheets for Datasets (Gebru et al., 2018)*
