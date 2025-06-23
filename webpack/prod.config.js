const path = require('path');
const { merge } = require('webpack-merge');
const commonConfig = require('./common.config');

// This variable should mirror the one from config/settings/production.py
const staticUrl = '/static/';

module.exports = merge(commonConfig, {
  mode: 'production',
  devtool: 'source-map',
  bail: true,
  output: {
    // path: path.resolve(
    //   __dirname,
    //   '../edward_donohue/static/production_bundles/',
    // ),
    publicPath: `${staticUrl}webpack_bundles/`,
  },
});
