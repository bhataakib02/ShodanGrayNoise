# generate_report.py - build charts and a PDF summary from analyzed_ips.csv
import pandas as pd
from pathlib import Path
import matplotlib.pyplot as plt
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
base = Path(__file__).parent.parent
df = pd.read_csv(base / 'data' / 'analyzed_ips.csv')
charts = base / 'results' / 'charts'
# Country distribution
country_counts = df['country'].fillna('Unknown').value_counts()
ax = country_counts.plot(kind='bar')
ax.set_title('IP Distribution by Country')
ax.set_xlabel('Country')
ax.set_ylabel('Count')
plt.tight_layout()
plt.savefig(charts / 'country_distribution.png')
plt.close()
# Classification pie
cls_counts = df['classification'].value_counts()
cls_counts.plot(kind='pie', autopct="%1.1f%%")
plt.title('Classification Breakdown')
plt.ylabel('')
plt.tight_layout()
plt.savefig(charts / 'classification_breakdown.png')
plt.close()
# Save PDF
doc = SimpleDocTemplate(base / 'results' / 'summary_report.pdf')
styles = getSampleStyleSheet()
elems = [Paragraph('Internet Scan Traffic Analysis (Simulated)', styles['Title']), Spacer(1,12)]
elems.append(Paragraph(f'Total IPs analyzed: {len(df)}', styles['Normal'])); elems.append(Spacer(1,12))
elems.append(Image(charts / 'country_distribution.png', width=400, height=200)); elems.append(Spacer(1,12))
elems.append(Image(charts / 'classification_breakdown.png', width=400, height=200)); elems.append(Spacer(1,12))
# Small table of top 10 IPs
table_data = [['IP','Country','Ports','Classification','GN Name']]
for _,r in df.head(10).iterrows():
    table_data.append([r['ip'], r['country'], str(r['ports']), r['classification'], r.get('gn_name','')])
t = Table(table_data, hAlign='LEFT')
t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.lightgrey),('GRID',(0,0),(-1,-1),0.5,colors.grey)]))
elems.append(t)
doc.build(elems)
print('Generated results/summary_report.pdf and charts.')
