/**
 * @file FormPedido.cpp
 * @brief Implementación del formulario de registro de pedidos.
 */

#include "FormPedido.h"
#include "ServicioRutas.h"
#include "IEstrategiaTarifa.h"
#include <QVBoxLayout>
#include <QFormLayout>
#include <QGroupBox>
#include <QMessageBox>

namespace siger {

FormPedido::FormPedido(QWidget* parent)
    : QWidget(parent)
{
    setupUi();
}

void FormPedido::setupUi() {
    auto mainLayout = new QVBoxLayout(this);
    mainLayout->setContentsMargins(10, 10, 10, 10);

    auto grpForm = new QGroupBox("Nuevo Pedido de Entrega", this);
    auto formLayout = new QFormLayout(grpForm);
    formLayout->setSpacing(10);

    m_txtDescripcion = new QLineEdit(this);
    m_txtDescripcion->setPlaceholderText("Ej: Documentos urgentes, laptop, etc.");
    formLayout->addRow("Descripción:", m_txtDescripcion);

    m_cmbTipo = new QComboBox(this);
    m_cmbTipo->addItem("Estándar");
    m_cmbTipo->addItem("Frágil (Cuidado especial)");
    formLayout->addRow("Tipo de Paquete:", m_cmbTipo);

    m_spnPeso = new QDoubleSpinBox(this);
    m_spnPeso->setRange(0.1, 2000.0);
    m_spnPeso->setValue(3.5);
    m_spnPeso->setSuffix(" kg");
    formLayout->addRow("Peso:", m_spnPeso);

    m_spnVolumen = new QDoubleSpinBox(this);
    m_spnVolumen->setRange(0.001, 15.0);
    m_spnVolumen->setDecimals(3);
    m_spnVolumen->setSingleStep(0.005);
    m_spnVolumen->setValue(0.010);
    m_spnVolumen->setSuffix(" m³");
    m_spnVolumen->setToolTip("Volumen en m³ (Ej: 0.010 m³ estándar, 0.180 m³ 15kg plumas)");
    formLayout->addRow("Volumen:", m_spnVolumen);

    const QStringList ubicaciones = {
        "Plaza de Armas",
        "Calle Mercaderes 120",
        "Calle San Francisco 204",
        "Mirador de Yanahuara",
        "Av. Ejercito 450",
        "Av. Cayma 310",
        "Urb. Umacollo B-12",
        "UNSA Ingenierias (Av. Independencia)",
        "Av. Venezuela 800 (UNSA)",
        "Av. Lambramani 105",
        "Mall Aventura Porongoche",
        "Av. Dolores 890",
        "Plaza Mayta Capac (Miraflores)",
        "Parque Selva Alegre",
        "Mirador de Sachaca",
        "Terminal Terrestre Arequipa",
        "Cerro Colorado (Plaza Las Americas)",
        "Parque Industrial",
        "Plaza de Paucarpata",
        "Molino de Sabandia",
        "Monasterio de Santa Catalina",
        "Mercado San Camilo",
        "Hospital Regional Honorio Delgado",
        "Hospital Goyeneche",
        "Estadio Melgar (IV Centenario)",
        "Real Plaza Arequipa (Cayma)",
        "Plaza de Cayma (San Miguel)",
        "Plataforma Andres Avelino Caceres",
        "Balneario de Tingo",
        "Urb. Vallecito"
    };

    m_cmbOrigen = new QComboBox(this);
    m_cmbOrigen->addItems(ubicaciones);
    m_cmbOrigen->setCurrentIndex(0);
    formLayout->addRow("Punto de Origen:", m_cmbOrigen);

    m_cmbDestino = new QComboBox(this);
    m_cmbDestino->addItems(ubicaciones);
    m_cmbDestino->setCurrentIndex(3);
    formLayout->addRow("Punto de Destino:", m_cmbDestino);

    m_spnDistancia = new QDoubleSpinBox(this);
    m_spnDistancia->setRange(0.5, 100.0);
    m_spnDistancia->setValue(6.8);
    m_spnDistancia->setSuffix(" km");
    formLayout->addRow("Distancia Est.:", m_spnDistancia);

    m_cmbVehiculo = new QComboBox(this);
    m_cmbVehiculo->addItem("Dron Aéreo (hasta 3kg / 0.008m³)");
    m_cmbVehiculo->addItem("Moto (hasta 15kg / 0.04m³)");
    m_cmbVehiculo->addItem("Auto (hasta 100kg / 0.40m³)");
    m_cmbVehiculo->addItem("Camión (hasta 2000kg / 8.00m³)");
    formLayout->addRow("Vehículo Sugerido:", m_cmbVehiculo);

    m_lblCosto = new QLabel("S/. 0.00", this);
    m_lblCosto->setStyleSheet("font-weight: bold; font-size: 14px; color: #2E7D32; background: #E8F5E9; padding: 4px 8px; border-radius: 4px;");
    formLayout->addRow("Tarifa Estimada:", m_lblCosto);

    // Sugerir el vehículo óptimo según el peso, volumen y tipo de paquete (Dron, Moto, Auto, Camión)
    auto sugerirVehiculo = [this]() {
        double valPeso = m_spnPeso->value();
        double valVol  = m_spnVolumen->value();
        bool esFragil  = m_cmbTipo->currentText().contains("Frágil", Qt::CaseInsensitive);

        if (valPeso > 100.0 || valVol > 0.40) {
            m_cmbVehiculo->setCurrentIndex(3); // Camión (hasta 2000kg / 8.00m³)
        } else if (valPeso > 15.0 || valVol > 0.04) {
            m_cmbVehiculo->setCurrentIndex(2); // Auto (hasta 100kg / 0.40m³)
        } else if (valPeso <= 3.0 && valVol <= 0.008 && esFragil) {
            m_cmbVehiculo->setCurrentIndex(0); // Dron Aéreo para paquetes médicos/frágiles ultraligeros
        } else {
            m_cmbVehiculo->setCurrentIndex(1); // Moto (hasta 15kg / 0.04m³)
        }
        actualizarEstimaciones();
    };

    connect(m_spnPeso, QOverload<double>::of(&QDoubleSpinBox::valueChanged), this, sugerirVehiculo);
    connect(m_spnVolumen, QOverload<double>::of(&QDoubleSpinBox::valueChanged), this, sugerirVehiculo);
    connect(m_cmbTipo, &QComboBox::currentTextChanged, this, sugerirVehiculo);

    connect(m_cmbOrigen, &QComboBox::currentTextChanged, this, &FormPedido::actualizarEstimaciones);
    connect(m_cmbDestino, &QComboBox::currentTextChanged, this, &FormPedido::actualizarEstimaciones);
    connect(m_spnDistancia, QOverload<double>::of(&QDoubleSpinBox::valueChanged), this, [this]() {
        // Recalcular costo si el usuario altera manualmente la distancia
        bool esFragil = m_cmbTipo->currentText().contains("Frágil", Qt::CaseInsensitive);
        double dist = m_spnDistancia->value();
        double pesoFacturable = std::max(m_spnPeso->value(), m_spnVolumen->value() * 200.0);
        double costo = 0.0;
        if (pesoFacturable > 100.0) {
            costo = TarifaPesadaStrategy().calcularTarifa(dist, pesoFacturable, esFragil);
        } else if (esFragil) {
            costo = TarifaFragilStrategy().calcularTarifa(dist, pesoFacturable, esFragil);
        } else {
            costo = TarifaEstandarStrategy().calcularTarifa(dist, pesoFacturable, esFragil);
        }
        m_lblCosto->setText(QString("S/. %1").arg(costo, 0, 'f', 2));
    });

    actualizarEstimaciones();

    m_btnRegistrar = new QPushButton("➕ Registrar Pedido", this);
    m_btnRegistrar->setStyleSheet("background-color: #0288D1; color: white; font-weight: bold; padding: 8px; border-radius: 4px;");
    formLayout->addRow(m_btnRegistrar);

    mainLayout->addWidget(grpForm);
    mainLayout->addStretch();

    connect(m_btnRegistrar, &QPushButton::clicked, this, &FormPedido::onBtnRegistrarClicked);
}

void FormPedido::actualizarEstimaciones() {
    QString o = m_cmbOrigen->currentText();
    QString d = m_cmbDestino->currentText();
    double km = ServicioRutas::instancia().calcularDistanciaKm(o, d);
    m_spnDistancia->setValue(km);

    double peso = m_spnPeso->value();
    double vol  = m_spnVolumen->value();
    double pesoFacturable = std::max(peso, vol * 200.0);
    bool esFragil = m_cmbTipo->currentText().contains("Frágil", Qt::CaseInsensitive);

    double costo = 0.0;
    if (pesoFacturable > 100.0) {
        costo = TarifaPesadaStrategy().calcularTarifa(km, pesoFacturable, esFragil);
    } else if (esFragil) {
        costo = TarifaFragilStrategy().calcularTarifa(km, pesoFacturable, esFragil);
    } else {
        costo = TarifaEstandarStrategy().calcularTarifa(km, pesoFacturable, esFragil);
    }
    m_lblCosto->setText(QString("S/. %1").arg(costo, 0, 'f', 2));
}

void FormPedido::onBtnRegistrarClicked() {
    QString desc = m_txtDescripcion->text().trimmed();
    if (desc.isEmpty()) {
        desc = "Paquete de envío estándar";
    }

    QString tipo = m_cmbTipo->currentText();
    double peso = m_spnPeso->value();
    double volumen = m_spnVolumen->value();
    QString origen = m_cmbOrigen->currentText();
    QString destino = m_cmbDestino->currentText();
    double dist = m_spnDistancia->value();
    QString vehiculo = m_cmbVehiculo->currentText();

    bool esFragil = tipo.contains("Frágil", Qt::CaseInsensitive);
    double pesoFacturable = std::max(peso, volumen * 200.0);
    double costo = 0.0;
    if (pesoFacturable > 100.0) {
        costo = TarifaPesadaStrategy().calcularTarifa(dist, pesoFacturable, esFragil);
    } else if (esFragil) {
        costo = TarifaFragilStrategy().calcularTarifa(dist, pesoFacturable, esFragil);
    } else {
        costo = TarifaEstandarStrategy().calcularTarifa(dist, pesoFacturable, esFragil);
    }

    emit sigNuevoPedido(tipo, desc, peso, volumen, origen, destino, dist, vehiculo, costo);

    m_txtDescripcion->clear();
    m_spnPeso->setValue(2.0); // Reset a 2.0 kg
    m_spnVolumen->setValue(0.010); // Reset a 0.010 m³
}

} // namespace siger
