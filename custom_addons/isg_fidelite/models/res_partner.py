from odoo import api, fields, models


class ResPartner(models.Model):
    _inherit = 'res.partner'

    fidelite_mouvement_ids = fields.One2many('isg.fidelite.mouvement', 'partner_id', string='Mouvements')
    fidelite_points = fields.Integer(string='Points', compute='_compute_fidelite', store=True)
    fidelite_niveau = fields.Selection(
        [('bronze', 'Bronze'), ('argent', 'Argent'), ('or', 'Or')],
        string='Niveau', compute='_compute_fidelite', store=True)

    @api.depends('fidelite_mouvement_ids.points')
    def _compute_fidelite(self):
        for partner in self:
            total = sum(partner.fidelite_mouvement_ids.mapped('points'))
            partner.fidelite_points = total
            if total >= 500:
                partner.fidelite_niveau = 'or'
            elif total >= 100:
                partner.fidelite_niveau = 'argent'
            else:
                partner.fidelite_niveau = 'bronze'

    def action_bonus_fidelite(self):
        """Bouton (et appel n8n) : ajoute 50 points bonus."""
        for partner in self:
            self.env['isg.fidelite.mouvement'].create({
                'partner_id': partner.id,
                'points': 50,
                'motif': 'Bonus',
            })
        return True

    @api.model
    def get_fidelite_info(self, email):
        """Appel n8n : retourne les points et le niveau d'un client."""
        partner = self.search([('email', '=ilike', email)], limit=1)
        if not partner:
            return {'trouve': False}
        return {
            'trouve': True,
            'partner_id': partner.id,
            'nom': partner.name,
            'points': partner.fidelite_points,
            'niveau': partner.fidelite_niveau or 'bronze',
        }
