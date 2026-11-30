/**
 * @file Pedido.cpp
 */
#include "Pedido.h"
#include "IEstrategiaTarifa.h"

namespace siger {

Pedido::Pedido(const std::string& id,
               std::shared_ptr<Paquete> paquete,
               const std::string& origen,
               const std::string& destino,
               double distanciaKm,
               const std::string& tipoVehiculo)
    : m_id(id)
    , m_paquete(std::move(paquete))
    , m_origen(origen)
    , m_destino(destino)
    , m_distanciaKm(distanciaKm)
    , m_tipoVehiculoRequerido(tipoVehiculo)
{
    // Cálculo inicial de tarifa según estrategia adecuada (usando peso facturable en logística: max(peso, vol * 200))
    double peso = m_paquete ? m_paquete->getPesoKg() : 1.0;
    double vol  = m_paquete ? m_paquete->getVolumenM3() : 0.01;
    double pesoFacturable = std::max(peso, vol * 200.0);
    bool esFragil = m_paquete && m_paquete->requiereManejoEspecial();
    if (pesoFacturable > 100.0) {
        m_costoEnvio = TarifaPesadaStrategy().calcularTarifa(m_distanciaKm, pesoFacturable, esFragil);
    } else if (esFragil) {
        m_costoEnvio = TarifaFragilStrategy().calcularTarifa(m_distanciaKm, pesoFacturable, esFragil);
    } else {
        m_costoEnvio = TarifaEstandarStrategy().calcularTarifa(m_distanciaKm, pesoFacturable, esFragil);
    }
}

std::string Pedido::getTipoVehiculoRequerido() const {
    if (!m_tipoVehiculoRequerido.empty() &&
        m_tipoVehiculoRequerido != "Auto-asignación" &&
        m_tipoVehiculoRequerido != "Flexible" &&
        m_tipoVehiculoRequerido != "Cualquiera") {
        return m_tipoVehiculoRequerido;
    }
    double peso = m_paquete ? m_paquete->getPesoKg() : 1.0;
    double vol  = m_paquete ? m_paquete->getVolumenM3() : 0.01;

    // Si excede el peso (100 kg) o el volumen (0.40 m³) del Auto -> Camión
    if (peso > 100.0 || vol > 0.40) return "Camion";
    // Si excede el peso (15 kg) o el volumen (0.04 m³) de la Moto -> Auto
    // (Ejemplo de la cátedra: 15 kg de plumas con vol = 0.18 m³ se asigna a Auto)
    if (peso > 15.0 || vol > 0.04) return "Auto";
    // Si cabe en peso y volumen en la moto
    return "Moto";
}

bool Pedido::esCompatibleCon(const std::string& tipoVehiculo, double capacidadKg, double capacidadVolumenM3) const {
    double peso = m_paquete ? m_paquete->getPesoKg() : 0.0;
    double vol  = m_paquete ? m_paquete->getVolumenM3() : 0.0;
    if (peso > capacidadKg) {
        return false;
    }
    if (capacidadVolumenM3 > 0.0 && vol > capacidadVolumenM3) {
        return false;
    }
    // Si se exigió un vehículo exclusivo y específico, debe coincidir exactamente
    if (!m_tipoVehiculoRequerido.empty() &&
        m_tipoVehiculoRequerido != "Auto-asignación" &&
        m_tipoVehiculoRequerido != "Flexible" &&
        m_tipoVehiculoRequerido != "Cualquiera") {
        return m_tipoVehiculoRequerido == tipoVehiculo;
    }
    // Si no se exigió exclusividad, cualquier vehículo con capacidad suficiente puede transportarlo
    return true;
}

std::string Pedido::getEstadoStr() const {
    switch (m_estado) {
        case EstadoPedido::NUEVO:       return "NUEVO";
        case EstadoPedido::ASIGNADO:    return "ASIGNADO";
        case EstadoPedido::EN_CAMINO:   return "EN CAMINO";
        case EstadoPedido::COMPLETADO:  return "COMPLETADO";
        case EstadoPedido::FALLIDO:     return "FALLIDO";
        default:                        return "DESCONOCIDO";
    }
}

int Pedido::getPrioridad() const {
    return m_paquete ? m_paquete->calcularPrioridad() : 0;
}

} // namespace siger
