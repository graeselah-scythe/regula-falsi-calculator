from flask import Flask, request
import math

app = Flask(__name__)

def regula_falsi(f, a, b, tol=1e-6, max_iter=50):
    """Regula Falsi Method"""
    steps = []
    
    fa = f(a)
    fb = f(b)
    
    if fa * fb >= 0:
        return None, 0, []
    
    for i in range(max_iter):
        c = (a * fb - b * fa) / (fb - fa)
        fc = f(c)
        
        steps.append({
            "iteration": i + 1,
            "a": round(a, 6),
            "b": round(b, 6),
            "c": round(c, 6),
            "f_c": round(fc, 6)
        })
        
        if abs(fc) < tol or abs(b - a) < tol:
            return c, i + 1, steps
        
        if fa * fc < 0:
            b = c
            fb = fc
        else:
            a = c
            fa = fc
    
    return c, max_iter, steps

# MY OWN FUNCTIONS (Original)
def f1(x): return x**3 - 2*x - 5
def f2(x): return x**2 - 8
def f3(x): return math.cos(x) - 0.5*x
def f4(x): return math.log(x) - 2
def f5(x): return math.exp(x) - 5

FUNCTIONS = {
    "x³ - 2x - 5": f1,
    "x² - 8": f2,
    "cos x - 0.5x": f3,
    "ln x - 2": f4,
    "e^x - 5": f5
}

# BLUE & WHITE THEME (NO DARK MODE) - FIXED TABLE VISIBILITY
HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Regula Falsi Method | Numerical Methods Calculator</title>
    <style>
        :root {
            --bg-primary: #f0f4f8;
            --bg-secondary: #ffffff;
            --bg-card: #ffffff;
            --text-primary: #1a2a4f;
            --text-secondary: #4a5568;
            --border-color: #e2e8f0;
            --accent-color: #2563eb;
            --accent-hover: #1d4ed8;
            --accent-light: #dbeafe;
            --success-color: #10b981;
            --error-color: #ef4444;
            --table-header: #e0e7ff;
            --shadow: 0 1px 3px rgba(0,0,0,0.1);
        }
        
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background-color: var(--bg-primary);
            color: var(--text-primary);
            line-height: 1.6;
        }
        
        .container {
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
        }
        
        .header {
            text-align: center;
            padding: 40px 20px;
            background: linear-gradient(135deg, var(--accent-color) 0%, var(--accent-hover) 100%);
            border-radius: 20px;
            margin-bottom: 30px;
            color: white;
        }
        
        .header h1 {
            font-size: 2.5em;
            margin-bottom: 10px;
        }
        
        .card {
            background: var(--bg-card);
            border-radius: 16px;
            padding: 25px;
            margin-bottom: 25px;
            box-shadow: var(--shadow);
            border: 1px solid var(--border-color);
        }
        
        .card h2 {
            color: var(--accent-color);
            margin-bottom: 20px;
            border-bottom: 2px solid var(--accent-light);
            padding-bottom: 10px;
        }
        
        .formula-box {
            background: var(--accent-light);
            border-left: 4px solid var(--accent-color);
            padding: 20px;
            border-radius: 12px;
            text-align: center;
            font-size: 1.3em;
            font-family: monospace;
            font-weight: bold;
            margin: 20px 0;
            color: var(--text-primary);
        }
        
        .examples-grid {
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 25px;
            margin-bottom: 30px;
        }
        
        .example-card {
            background: var(--bg-primary);
            border-radius: 12px;
            padding: 20px;
            border: 1px solid var(--border-color);
        }
        
        .example-card h3 {
            color: var(--accent-color);
            margin-bottom: 15px;
        }
        
        .step {
            margin: 12px 0;
            padding: 8px;
            background: var(--bg-card);
            border-radius: 8px;
            color: var(--text-primary);
        }
        
        .root-answer {
            background: var(--accent-light);
            padding: 12px;
            border-radius: 10px;
            margin-top: 15px;
            text-align: center;
            font-weight: bold;
            color: var(--accent-color);
        }
        
        .form-group {
            margin-bottom: 20px;
        }
        
        label {
            display: block;
            margin-bottom: 8px;
            font-weight: 500;
            color: var(--text-primary);
        }
        
        select, input {
            width: 100%;
            padding: 12px;
            border: 1px solid var(--border-color);
            border-radius: 8px;
            background: var(--bg-primary);
            color: var(--text-primary);
            font-size: 14px;
        }
        
        button {
            background: var(--accent-color);
            color: white;
            padding: 12px 30px;
            border: none;
            border-radius: 8px;
            font-size: 16px;
            font-weight: 500;
            cursor: pointer;
            width: 100%;
        }
        
        button:hover {
            background: var(--accent-hover);
        }
        
        .table-wrapper {
            overflow-x: auto;
            margin-top: 20px;
        }
        
        table {
            width: 100%;
            border-collapse: collapse;
            background: white;
            border-radius: 12px;
            overflow: hidden;
        }
        
        th {
            background: linear-gradient(135deg, #2563eb 0%, #1d4ed8 100%);
            color: white;
            padding: 14px;
            text-align: center;
            font-weight: 600;
            font-size: 14px;
        }
        
        td {
            padding: 12px;
            text-align: center;
            color: #1a2a4f;
            background: white;
            border-bottom: 1px solid #e2e8f0;
        }
        
        tr:hover td {
            background: #f0f4f8;
        }
        
        .result-box {
            padding: 20px;
            border-radius: 12px;
            margin-top: 20px;
        }
        
        .result-box.success {
            background: linear-gradient(135deg, #10b981 0%, #059669 100%);
            color: white;
        }
        
        .result-box.success h3 {
            color: white;
            margin-bottom: 15px;
        }
        
        .result-box.success p {
            color: white;
        }
        
        .result-box.success td {
            color: #1a2a4f;
            background: white;
        }
        
        .result-box.success th {
            background: linear-gradient(135deg, #2563eb 0%, #1d4ed8 100%);
            color: white;
        }
        
        .result-box.error {
            background: linear-gradient(135deg, #ef4444 0%, #dc2626 100%);
            color: white;
        }
        
        .result-box.error h3 {
            color: white;
        }
        
        .footer {
            text-align: center;
            padding: 20px;
            color: var(--text-secondary);
            margin-top: 20px;
        }
        
        @media (max-width: 768px) {
            .examples-grid {
                grid-template-columns: 1fr;
                gap: 20px;
            }
            .header h1 {
                font-size: 1.8em;
            }
            th, td {
                padding: 8px;
                font-size: 12px;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>Regula Falsi Method</h1>
            <p>False Position Method for Root Finding | Numerical Methods Calculator</p>
        </div>
        
        <div class="card">
            <h2>📖 Mathematical Discussion</h2>
            <p>The <strong>Regula Falsi</strong> (False Position) method is a root-finding algorithm that combines the reliability of the bisection method with the speed of the secant method.</p>
            
            <div class="formula-box">
                <strong>Formula:</strong><br>
                c = [a·f(b) - b·f(a)] / [f(b) - f(a)]
            </div>
            
            <h3>Algorithm Steps:</h3>
            <ul>
                <li>Find interval [a, b] where f(a) and f(b) have opposite signs</li>
                <li>Calculate c using the false position formula</li>
                <li>Evaluate f(c) to check if it's the root</li>
                <li>If |f(c)| &lt; tolerance, stop - root found</li>
                <li>If f(a)·f(c) &lt; 0, set b = c, otherwise set a = c</li>
                <li>Repeat until convergence or max iterations reached</li>
            </ul>
        </div>
        
        <!-- Worked Examples Section -->
        <div class="examples-grid">
            <div class="example-card">
                <h2>📝 Example 1: x³ - 2x - 5 = 0</h2>
                <div class="step">
                    <strong>Step 1:</strong> Find interval with sign change<br>
                    f(2) = 8 - 4 - 5 = -1 (negative)<br>
                    f(3) = 27 - 6 - 5 = 16 (positive)<br>
                    ✓ Root lies in [2, 3]
                </div>
                <div class="step">
                    <strong>Step 2:</strong> Apply Regula Falsi formula<br>
                    c = [2×16 - 3×(-1)] / [16 - (-1)]<br>
                    c = [32 + 3] / 17 = 35/17 = 2.0588
                </div>
                <div class="step">
                    <strong>Step 3:</strong> f(2.0588) = (2.0588)³ - 2(2.0588) - 5<br>
                    = 8.73 - 4.12 - 5 = -0.39
                </div>
                <div class="step">
                    <strong>Step 4:</strong> Continue iterations until convergence
                </div>
                <div class="root-answer">
                    Final Root: <strong>x ≈ 2.094551</strong>
                </div>
            </div>
            
            <div class="example-card">
                <h2>📝 Example 2: e^x - 5 = 0</h2>
                <div class="step">
                    <strong>Step 1:</strong> Solve e^x = 5 (find ln 5)<br>
                    f(1) = 2.718 - 5 = -2.282 (negative)<br>
                    f(2) = 7.389 - 5 = 2.389 (positive)<br>
                    ✓ Root lies in [1, 2]
                </div>
                <div class="step">
                    <strong>Step 2:</strong> Apply formula<br>
                    c = [1×2.389 - 2×(-2.282)] / [2.389 - (-2.282)]<br>
                    c = [2.389 + 4.564] / 4.671 = 6.953/4.671 = 1.488
                </div>
                <div class="step">
                    <strong>Step 3:</strong> f(1.488) = 4.428 - 5 = -0.572
                </div>
                <div class="step">
                    <strong>Step 4:</strong> Continue iterations until convergence
                </div>
                <div class="root-answer">
                     Final Root: <strong>x ≈ 1.609438</strong> (ln 5)
                </div>
            </div>
        </div>
        
        <!-- Interactive Calculator -->
        <div class="card" style="margin-top: 15px;">
            <h2>Calculator</h2>
            <form method="POST">
                <div class="form-group">
                    <label>Select Function:</label>
                    <select name="function">
                        <option value="x³ - 2x - 5" {% if selected_function == 'x³ - 2x - 5' %}selected{% endif %}>x³ - 2x - 5</option>
                        <option value="x² - 8" {% if selected_function == 'x² - 8' %}selected{% endif %}>x² - 8</option>
                        <option value="cos x - 0.5x" {% if selected_function == 'cos x - 0.5x' %}selected{% endif %}>cos x - 0.5x</option>
                        <option value="ln x - 2" {% if selected_function == 'ln x - 2' %}selected{% endif %}>ln x - 2</option>
                        <option value="e^x - 5" {% if selected_function == 'e^x - 5' %}selected{% endif %}>e^x - 5</option>
                    </select>
                </div>
                
                <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 20px;">
                    <div class="form-group">
                        <label>Lower Bound (a):</label>
                        <input type="number" name="a" step="any" value="{{ a_value }}" required placeholder="e.g., 2">
                    </div>
                    
                    <div class="form-group">
                        <label>Upper Bound (b):</label>
                        <input type="number" name="b" step="any" value="{{ b_value }}" required placeholder="e.g., 3">
                    </div>
                </div>
                
                <div class="form-group">
                    <label>Tolerance:</label>
                    <input type="number" name="tol" step="any" value="{{ tol_value }}" placeholder="0.000001">
                </div>
                
                <button type="submit">Calculate Root</button>
            </form>
            
            {result_html}
        </div>
        
        <div class="footer">
            <p>Numerical Methods Calculator | Regula Falsi (False Position) Method</p>
        </div>
    </div>
</body>
</html>
"""

@app.route('/', methods=['GET', 'POST'])
def index():
    result_html = ""
    
    # Default values
    selected_function = "x³ - 2x - 5"
    a_value = ""
    b_value = ""
    tol_value = "1e-6"
    
    if request.method == 'POST':
        try:
            selected_function = request.form.get('function')
            a = float(request.form.get('a'))
            b = float(request.form.get('b'))
            tol = float(request.form.get('tol', 1e-6))
            
            # Store values to retain in form
            a_value = a
            b_value = b
            tol_value = tol
            
            f = FUNCTIONS[selected_function]
            root, iterations, steps = regula_falsi(f, a, b, tol)
            
            if root is not None:
                result_html = f'''
                <div class="result-box success">
                    <h3>✓ Root Found Successfully</h3>
                    <p><strong>Root Value:</strong> x = {root:.10f}</p>
                    <p><strong>Iterations:</strong> {iterations}</p>
                    <div class="table-wrapper">
                        <table>
                            <thead>
                                <tr>
                                    <th>Iteration</th>
                                    <th>a</th>
                                    <th>b</th>
                                    <th>c</th>
                                    <th>f(c)</th>
                                </tr>
                            </thead>
                            <tbody>
                '''
                for step in steps:
                    result_html += f'''
                        <tr>
                            <td>{step["iteration"]}</td>
                            <td>{step["a"]}</td>
                            <td>{step["b"]}</td>
                            <td>{step["c"]}</td>
                            <td>{step["f_c"]}</td>
                        </tr>
                    '''
                result_html += '''
                            </tbody>
                        </table>
                    </div>
                </div>
                '''
            else:
                result_html = f'<div class="result-box error"><h3>✗ Error</h3><p>f({a}) and f({b}) must have opposite signs!</p></div>'
        except Exception as e:
            result_html = f'<div class="result-box error"><h3>✗ Error</h3><p>{str(e)}</p></div>'
            # Keep the values that were entered
            a_value = request.form.get('a', '')
            b_value = request.form.get('b', '')
            tol_value = request.form.get('tol', '1e-6')
            selected_function = request.form.get('function', "x³ - 2x - 5")
    
    # Replace template variables
    html_output = HTML.replace('{result_html}', result_html)
    html_output = html_output.replace('{{ selected_function }}', selected_function)
    html_output = html_output.replace('{{ a_value }}', str(a_value))
    html_output = html_output.replace('{{ b_value }}', str(b_value))
    html_output = html_output.replace('{{ tol_value }}', str(tol_value))
    
    # Fix the placeholder replacement
    html_output = html_output.replace('value="{{ a_value }}"', f'value="{a_value}"' if a_value else 'placeholder="e.g., 2"')
    html_output = html_output.replace('value="{{ b_value }}"', f'value="{b_value}"' if b_value else 'placeholder="e.g., 3"')
    html_output = html_output.replace('value="{{ tol_value }}"', f'value="{tol_value}"' if tol_value else 'placeholder="0.000001"')
    
    return html_output

if __name__ == '__main__':
    app.run(debug=True)