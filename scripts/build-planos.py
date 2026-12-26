"""Gera os cards de planos e as opções do formulário de matrícula a partir de planos.json.

Uso:
    python3 scripts/build-planos.py          grava as alterações em index.html
    python3 scripts/build-planos.py --check  só confere se index.html está atualizado
"""
import json
import sys
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / 'index.html'
PLANOS = ROOT / 'planos.json'

GRID = ('<!-- PLANOS:GRID:START -->', '<!-- PLANOS:GRID:END -->')
FORM = ('<!-- PLANOS:FORM:START -->', '<!-- PLANOS:FORM:END -->')


def e(text):
    return escape(text, quote=True)


def card(plano):
    badge = ''
    if plano.get('destaque'):
        badge = (f'\n        <div class="featured-badge"><i aria-hidden="true" class="fa-solid fa-star"></i> '
                 f'{e(plano["destaque"])}</div>')
    publico = f'\n        <p class="horario-sub">{e(plano["publico"])}</p>' if plano.get('publico') else ''
    horarios = '\n'.join(
        f'          <li><i aria-hidden="true" class="fa-solid fa-chevron-right"></i>{e(h)}</li>'
        for h in plano['horarios']
    )
    destaque = ' featured' if plano.get('destaque') else ''
    return f'''      <article class="horario-card plano-card{destaque} fade-in" id="plano-{e(plano["id"])}">{badge}
        <div class="horario-icon"><i aria-hidden="true" class="fa-solid {e(plano["icone"])}"></i></div>
        <h3 class="horario-title">{e(plano["nome"])}</h3>{publico}
        <ul class="horario-times">
{horarios}
        </ul>
        <p class="horario-note"><i aria-hidden="true" class="fa-solid fa-calendar-days"></i>{e(plano["dias"])}</p>
        <div class="plano-foot">
          <div class="plano-price"><span class="currency">R$</span> {plano["preco"]}<small>/mês</small></div>
          <a class="plano-cta" href="#matricula" data-plano="{e(plano["id"])}" aria-label="Quero este plano: {e(plano["form"]["nome"])}">Quero este plano</a>
        </div>
      </article>'''


def option(plano):
    form = plano['form']
    valor = f'{form["mensagem"]} — R$ {plano["preco"]}'
    return f'''                <label class="plan-option">
                  <input type="radio" name="plano" data-id="{e(plano["id"])}" value="{e(valor)}">
                  <span class="plan-option-info">
                    <span class="plan-option-name">{e(form["nome"])}</span>
                    <span class="plan-option-desc">{e(form["descricao"])}</span>
                  </span>
                  <span class="plan-option-price">R$ {plano["preco"]}</span>
                </label>
'''


def replace_between(source, markers, body):
    start, end = markers
    assert source.count(start) == 1 and source.count(end) == 1, f'Marcadores ausentes: {start}'
    head, rest = source.split(start)
    _, tail = rest.split(end)
    return f'{head}{start}\n{body}\n{end}{tail}'


def render(source, dados):
    planos = dados['planos']
    source = replace_between(source, GRID, '\n'.join(card(p) for p in planos))
    source = replace_between(source, FORM, '\n'.join(option(p) for p in planos).rstrip('\n'))
    return source


def main():
    dados = json.loads(PLANOS.read_text(encoding='utf-8'))
    ids = [p['id'] for p in dados['planos']]
    assert len(ids) == len(set(ids)), 'IDs de plano duplicados em planos.json'
    atual = INDEX.read_text(encoding='utf-8')
    novo = render(atual, dados)
    if '--check' in sys.argv:
        if novo != atual:
            sys.exit('index.html está desatualizado em relação a planos.json. Rode: python3 scripts/build-planos.py')
        print('Planos e formulário conferem com planos.json.')
        return
    INDEX.write_text(novo, encoding='utf-8')
    print(f'{len(dados["planos"])} planos gerados em index.html.')


if __name__ == '__main__':
    main()
